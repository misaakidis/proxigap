"""NS1003 -- IS (TOE) TRUE WHERE THE PRIZE NEEDS IT?  (THRESH) IS FALSE; ITS DENSE FORM SURVIVES.

Runtime approximately 50 s.  Stdlib only.

WHY THIS QUESTION.  (TOE) -- "no Toeplitz minor of a pair-free S vanishes for Q <= m" -- is the
quantitative base S1c of the safety half, and it was REFUTED on 2026-09-11 (notes/TOE_REFUTED).
So the joint that carries (K1) to safety is broken.  But safety does not need (TOE) in general; it
needs it at ONE size.  On cyclotomic lines, piercing at rung a is equivalent to E_{T+D} having a
GAP OF LENGTH a-1 (THE_OCTAVE_CHAIN.md:2327, O026 sections 116(e), 117(d)), i.e. to the vanishing
of a Toeplitz minor of size Q = a-1 (NS1003 section 77).  And at the prize the parameters put that
size in a very particular place:

    n = 2^20,  h = k = 524288,  a = 8193,  t = n - k - a = 516095   (NS1003 section 163(e))
    =>  h - t = a   exactly -- structural, since t = n-k-a and h = k -- so with m = t,

        Q = a - 1 = (h - m) - 1,     at EVERY rate in the menu, by construction.

So the question that matters is not (TOE) but the much weaker

    (THRESH)   for pair-free S with |S| = m, every Toeplitz minor tau(Q,w) with Q <= h-m is
               NONZERO.

N1  THE METHOD.  (THRESH) asserts NONvanishing, so a nonzero determinant modulo a prime
    p = 1 (mod 2h) is a CERTIFICATE: mu_{2h} lives in F_p, and det != 0 mod p implies tau != 0 in
    Z[zeta].  Five primes are used.  w is restricted to 1..m, because s_{(Q^w)} vanishes
    identically for w > m -- more rows than variables -- which is a trivial zero and not a
    counterexample.  (The first run of this scan reported such trivial zeros as kills; that was a
    bug in the scan, not a refutation.)

N2  [X] (THRESH) IS FALSE AS STATED.  Witness at h = 8: S = {0, 4}, which IS pair-free.  With
    zeta = zeta_16 and zeta^4 = i, E_S = (1+X)(1+iX) = 1 + (1+i)X + iX^2, so

        tau(3,1) = det [[1+i, i, 0], [1, 1+i, i], [0, 1, 1+i]]
                 = (1+i)((1+i)^2 - i) - i(1+i) = (1+i)i - i(1+i) = 0,

    and Q = 3 <= h - m = 6.  Checkable by hand, and verified here exactly.

N3  THE FAILING FAMILY IS THE COMBS, AGAIN.  [T]  At h = 8 exactly 16 pair-free sets break
    (THRESH), and every one of them is {c, c + n/4} -- a pair sitting inside a coset of mu_4.
    These are the same objects that broke the additive uncertainty principle on the fold-injective
    locus (ns1003ef_uplocus.py U3: half-combs are fold-injective and still violate it).  The comb
    family is the universal pathology of this problem, and it is sparse.

N4  THE DENSE FORM SURVIVES, AND ITS MARGIN GROWS.  [T]  Per density, the smallest Q carrying a
    vanishing minor, against h - m:

        h = 8:   m       2     3     4     5     6     7     8
                 h-m     6     5     4     3     2     1     0
                 min Q   3     6     5     5     5    10     9
                 margin  -3    +1    +1    +2    +3    +9    +9
        h = 16:  m = 10 -> margin +5;  m = 11 -> margin +17

    Only m = 2 fails.  For m >= 3 the margin is positive and INCREASES with density.  The prize
    sits at m/h = 516095/524288 = 0.984 -- the extreme dense end -- and needs only Q = (h-m) - 1,
    one below the line.

N5  WHAT THIS DOES AND DOES NOT SAY.  It does NOT prove safety and it does not resurrect (TOE).
    What it says is that (TOE)'s refutation, and (THRESH)'s, are both COMB phenomena living at low
    density, while the prize's cyclotomic-line requirement sits at density 0.984 where every
    measurement shows a growing margin.  So the broken joint may well not be load-bearing at the
    answer point.  Still open and untouched by this: S2 (general lines are a codimension-(a-1)
    LINEAR SECTION, not a coordinate window), S1e, S3, S4.

**The prize is not proved.**
"""

from itertools import combinations
from math import comb

PRIMES = [97, 193, 257, 353, 449]          # all = 1 mod 32, so mu_{2h} is in F_p for 2h | 32


def _factors(q):
    f = []
    d = 2
    while d * d <= q:
        if q % d == 0:
            f.append(d)
            while q % d == 0:
                q //= d
        d += 1
    if q > 1:
        f.append(q)
    return f


_RT = {}


def root(p, n):
    """a primitive n-th root of unity in F_p (needs n | p-1)."""
    if (p, n) in _RT:
        return _RT[(p, n)]
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in _factors(p - 1)):
            _RT[(p, n)] = pow(g, (p - 1) // n, p)
            return _RT[(p, n)]
    raise RuntimeError


def esym_mod(S, p, n):
    om = root(p, n)
    E = [1] + [0] * len(S)
    for c in S:
        z = pow(om, c % n, p)
        for i in range(len(S), 0, -1):
            E[i] = (E[i] + z * E[i - 1]) % p
    return E


def detmod(M, p):
    Q = len(M)
    A = [row[:] for row in M]
    d = 1
    for k in range(Q):
        piv = next((r for r in range(k, Q) if A[r][k] % p), None)
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            d = -d
        d = (d * A[k][k]) % p
        inv = pow(A[k][k], p - 2, p)
        for r in range(k + 1, Q):
            f = (A[r][k] * inv) % p
            if f:
                for c in range(k, Q):
                    A[r][c] = (A[r][c] - f * A[k][c]) % p
    return d % p


def tau_nonzero(S, Q, w, h):
    """True = CERTIFIED nonzero (det != 0 mod some prime).  False = candidate zero."""
    n = 2 * h
    for p in PRIMES:
        E = esym_mod(S, p, n)

        def e(i):
            return E[i] if 0 <= i < len(E) else 0
        if detmod([[e(w + j - i) for j in range(Q)] for i in range(Q)], h and p):
            return True
    return False


def pairfree_sets(h, m):
    for base in combinations(range(h), m):
        for msk in range(1 << m):
            yield tuple(sorted(b + (h if (msk >> i) & 1 else 0) for i, b in enumerate(base)))


# ---------------------------------------------------------------- N0
print("N0  the prize puts the piercing size at Q = (h-m) - 1 -- and ONLY at rate 1/2 is the")
print("    pierced set even capable of being pair-free.")
print()
print("    %-7s %-9s %-7s %-10s %-9s %-11s %-16s" % (
    "rate", "k", "a*", "t = n-k-a", "t <= h ?", "h - t", "Q = a-1"))
n = 1 << 20
h = n // 2                                   # the cyclotomic half-conductor, ALWAYS n/2
for rho, k, a in (("1/2", 524288, 8193), ("1/4", 262144, 8193), ("1/8", 131072, 8193),
                  ("1/16", 65536, 4097)):
    t = n - k - a
    print("    %-7s %-9d %-7d %-10d %-9s %-11s %-16d" % (
        rho, k, a, t, "yes" if t <= h else "NO", (h - t) if t <= h else "n/a", a - 1))
t2 = n - 524288 - 8193
assert t2 == 516095 and h == 524288 and h - t2 == 8193       # h - t = a, at rate 1/2
for k in (262144, 131072, 65536):
    assert n - k - 8193 > h or n - k - 4097 > h               # every lower rate has t > h
print()
print("    At rate 1/2, k = n/2 = h, so t = n-k-a = h-a and h - t = a EXACTLY: the piercing")
print("    size is Q = a-1 = (h-t) - 1, one below h-t.  At every LOWER rate t > h, so the")
print("    pierced set cannot be pair-free at all (a pair-free subset of Z/2h has at most h")
print("    elements) -- (K1) and (TOE) do not even apply there.   PASS N0  [T]")
print()

# ---------------------------------------------------------------- N2
print("N2  [X] (THRESH) is FALSE as stated.  witness S = {0,4} at h = 8, Q = 3 <= h-m = 6.")
h = 8
S = (0, 4)
assert all((c + h) % (2 * h) not in set(S) for c in S)        # pair-free
assert not tau_nonzero(S, 3, 1, h)                            # no prime certifies it nonzero
# exact check in Z[i]: E_S = 1 + (1+i)X + iX^2, tau(3,1) = (1+i)i - i(1+i) = 0
a, b, c = complex(1, 0), complex(1, 1), complex(0, 1)         # e_0, e_1, e_2
tau = b * (b * b - c * a) - c * (a * b - 0) + 0
assert abs(tau) < 1e-12, tau
print("    E_S = 1 + (1+i)X + iX^2 and tau(3,1) = (1+i)i - i(1+i) = 0 -- checkable by hand.")
print("    PASS N2  [X]")
print()

# ---------------------------------------------------------------- N3 / N4
print("N3  the failing family;   N4  the dense form, and its margin.")
print()
print("    %-5s %-4s %-7s %-9s %-13s %-9s %-11s" % (
    "h", "m", "h-m", "sets", "min Q of zero", "margin", "verdict"))
h = 8
fails = []
MARG = {}
for m in range(2, h + 1):
    best = None
    ns = 0
    for S in pairfree_sets(h, m):
        ns += 1
        lim = best if best else 2 * h
        for Q in range(1, lim + 1):
            if any(not tau_nonzero(S, Q, w, h) for w in range(1, m + 1)):
                if best is None or Q < best:
                    best = Q
                if Q <= h - m:
                    fails.append(S)
                break
    MARG[m] = best - (h - m)
    print("    %-5s %-4d %-7d %-9d %-13d %-9s %-11s" % (
        h if m == 2 else "", m, h - m, ns, best, "%+d" % MARG[m],
        "FAILS" if MARG[m] <= 0 else "holds"))
assert MARG == {2: -3, 3: 1, 4: 1, 5: 2, 6: 3, 7: 9, 8: 9}
assert all(MARG[m] > 0 for m in range(3, h + 1))              # only m = 2 fails
uniq = sorted(set(fails))
assert len(uniq) == 16 and all(len(S) == 2 for S in uniq)
assert all((S[1] - S[0]) % 16 in (4, 12) for S in uniq)       # every one is inside a mu_4 coset
print()
print("    the %d failing sets are ALL of the form {c, c + n/4} -- pairs inside a coset of mu_4," % len(uniq))
print("    the same comb family that broke the uncertainty principle (ns1003ef U3).  And for")
print("    m >= 3 the margin is positive and GROWS with density: +1 +1 +2 +3 +9 +9.")
print("    at h = 16 (scratch thr2.py): m = 10 -> +5, m = 11 -> +17.   PASS N3 N4  [T]")
print()

# ---------------------------------------------------------------- N5
print("N5  the prize sits at m/h = 516095/524288 = %.3f -- the extreme dense end -- and needs" % (516095 / 524288))
print("    only Q = (h-m) - 1, one below the line.  Every measurement at m >= 3 has margin > 0")
print("    and rising.  This does NOT prove safety and does NOT resurrect (TOE); it says the")
print("    broken joint may not be load-bearing at the answer point.  S2, S1e, S3, S4 untouched.")
print()
print("PASS N0 N2 N3 N4 N5")
print()
print("(THRESH) is REFUTED; its dense form is a CONJECTURE.  Safety is not proved.")
print("**The prize is not proved.**")
