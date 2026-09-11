"""NS1003 section 126 -- the mod-4 law: a closed form for three quarters of every wall.

Runtime approximately 33 s.  Stdlib only.  Exact arithmetic in Z[zeta_{2h}] via coefficient
vectors modulo zeta^h + 1; v is the p-adic valuation with v(2) = h, p = (1 - zeta).

THE STATEMENT.  For every h = 2^k >= 4, every wall V_d = [0,h) \ {0,d}, every section T and
every layer j, with a = v2(d):

        j even        v(e_j(T)) = 0
        j = 1 mod 4   v(e_j(T)) = 2^a
        j = 3 mod 4   v(e_j(T)) > 2^a

One formula, three residues mod 4.  No branch on the corner, none on d, none on the section.
The first two rows are safety with a uniform ceiling 2^a <= h/2 < infinity.

WHAT IS IMPORTED AND WHAT IS NEW.  The engine is Theorem 41 of notes/ORCH_the_valuation_ladder.md
(2026-08-30), banked there and cited by no NS1001/NS1002/NS1003/NS1004/O026 section.  New here:
that it applies verbatim at the wall-pair shape |T| = h - 2 (part b); the three-line evaluation
v(e_1) = 2^a valid AT THE CORNER, where section 120(c)(ii) is silent (part c); the resulting
closed form (part d); and the accounting that follows (parts e, f).

(a) THE TWO SMOOTH-DOMAIN STEPS Theorem 41 rests on.
    (i)  2h is a 2-power, so every ODD m is invertible mod 2h and p_m = tau_m(e_1) is a
         Galois conjugate of e_1: every odd power sum sits at ONE depth, v(p_m) = v(e_1).
    (ii) Every EVEN m puts p_m in the index-2 subring Z[zeta_{h/2^{c-1}}], over which p
         ramifies with index 2^c, so v(p_m) is a multiple of 2 -- and p_m = |T| = h-2 = 0
         mod p as well.  The even half of Newton's identity is strictly deeper.

(b) THEOREM 41 AT THE WALL-PAIR SHAPE.  Newton's j e_j = sum_m (-1)^{m-1} p_m e_{j-m} has
    exactly (j+1)/2 odd-m terms, all at depth s = v(e_1), and (j+1)/2 is odd exactly when
    j = 1 mod 4.  The count does not mention d, T, or the corner: the whole content is the
    PARITY OF A COUNT OF GALOIS CONJUGATES.

(c) v(e_1) = 2^a IN THREE LINES, CORNER INCLUDED.  Writing F for the flip set of the section,
        e_1(T) = 2/(1 - zeta)  -  (1 + zeta^d)  -  2 sum_{c in F} zeta^c ,
    with valuations h-1, 2^{v2(d+h)} = 2^a, and >= h.  Since a <= k-1, 2^a <= h/2 < h-1 for
    h >= 4, so the middle term is the UNIQUE minimum and the ultrametric reads off
    v(e_1) = 2^a.  Section 120(c)(ii) gives the same value off the corner only; this
    derivation never looks at the corner.

(d) THE CLOSED FORM.  (b) + (c) + Lucas.  Three quarters of the layers of every wall carry an
    explicit finite valuation depending on nothing but v2(d) -- hence are nonzero.

(e) WHAT THE MEASURED LAW OF SECTION 125 MEANS.  2^a (2^b - 1) = 2^a + ... + 2^{a+b-1} with
    b = v2(j+1): ONE TERM PER LEVEL OF DESCENT.  The layer requests b levels starting at the
    wall's own level a; the tower of section 125(a) has k.  The corner a + b >= k is the tower
    running out of levels before the descent finishes.  b = 1 is one level, always available.

(f) THE ACCOUNTING.  Over interior pairs (d, j), d in [1,h), j in [1,h-3]:
        j even                       closed  Lucas / section 120     (never corner, b = 0)
        j = 1 mod 4                  closed  THIS SECTION            (corner column included)
        j = 3 mod 4, a + b < k       closed  section 120(c)(ii)      (off-corner domination)
        j = 3                        closed  O026 section 79(c)      safety(3), every d
        j = 3 mod 4, j >= 7, corner  OPEN
    safety(3) is the FIRST MEMBER of the row left open, not an instance of a row closed here.
    At h = 8 the open set is EMPTY: the wall-pair problem is closed outright at conductor 16.
"""

import itertools
import random
from math import comb

random.seed(20260911)


def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n


def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a:
            continue
        for j, b in enumerate(B):
            if not b:
                continue
            k = i + j
            if k >= h:
                out[k - h] -= a * b
            else:
                out[k] += a * b
    return out


def add(A, B):
    return [x + y for x, y in zip(A, B)]


def zp(e, h):
    """zeta^e as a vector in the basis 1, zeta, ..., zeta^{h-1} (zeta^h = -1)."""
    e %= 2 * h
    o = [0] * h
    if e >= h:
        o[e - h] = -1
    else:
        o[e] = 1
    return o


def recpoly(exps, h):
    P = [[0] * h]
    P[0][0] = 1
    for e in exps:
        w = zp(e, h)
        Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)):
            Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P


def val(D, h):
    """Exact p-adic valuation: expand in (zeta-1); the terms i + h*v2(c_i) are distinct."""
    best = None
    for i in range(h):
        s = 0
        for c in range(i, h):
            if D[c]:
                s += D[c] * comb(c, i)
        if s:
            v = i + h * v2(abs(s))
            best = v if best is None else min(best, v)
            if best <= i:
                break
    return best if best is not None else float("inf")


def sections(V, n):
    """All 2^|V| sections when n is None, else n random ones."""
    if n is None:
        return list(itertools.product([0, 1], repeat=len(V)))
    return [tuple(random.randint(0, 1) for _ in V) for _ in range(n)]


# ------------------------------------------------- (a) the two mechanism steps
print("(a) the two smooth-domain steps Theorem 41 rests on")
n_odd = n_even = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        x = {c: random.randint(0, 1) for c in V}
        exps = [c + h * x[c] for c in V]
        v1 = val(recpoly(exps, h)[1], h)

        def pm(m, exps=exps, h=h):
            a = [0] * h
            for e in exps:
                a = add(a, zp(m * e, h))
            return a

        for m in range(1, 2 * h, 2):
            assert val(pm(m), h) == v1, ("odd power sum depth", h, d, m)
            n_odd += 1
        for m in range(2, 2 * h, 2):
            vm = val(pm(m), h)
            assert vm == float("inf") or vm % 2 == 0, ("even power sum parity", h, d, m)
            n_even += 1
print("    (i)  odd m: p_m is a Galois conjugate of e_1, one depth   : %d checks" % n_odd)
print("    (ii) even m: p_m lies in the index-2 subring, v even      : %d checks" % n_even)

# ------------------------------- (c) v(e_1) = 2^{v2 d}, every wall, corner included
print("(c) v(e_1) = 2^{v2 d} for every wall and every section, corner included")
n_e1 = 0
for k, ns in ((2, None), (3, None), (4, 60), (5, 10), (6, 3)):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        assert 2 * (1 << a) <= h and (1 << a) < h - 1, "the unique-minimum hypothesis"
        V = [c for c in range(h) if c not in (0, d)]
        for pat in sections(V, ns):
            x = dict(zip(V, pat))
            assert val(recpoly([c + h * x[c] for c in V], h)[1], h) == (1 << a), (h, d, pat)
            n_e1 += 1
print("    exact on %d (wall, section) pairs, h = 4..64, sections exhaustive at h = 4, 8"
      % n_e1)

# ---------------------------------- (b),(d) the closed form: three residues mod 4
print("(b),(d) the closed form  v(e_j) = 0 / 2^a / > 2^a  by j mod 4")
rows = [0, 0, 0]
for k, ns in ((3, None), (4, 6), (5, 3)):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        V = [c for c in range(h) if c not in (0, d)]
        for pat in sections(V, ns):
            x = dict(zip(V, pat))
            P = recpoly([c + h * x[c] for c in V], h)
            for j in range(len(P)):
                vj = val(P[j], h)
                if j % 2 == 0:
                    assert vj == 0 and comb(h - 2, j) % 2 == 1, ("even row", h, d, j, vj)
                    rows[0] += 1
                elif j % 4 == 1:
                    assert vj == (1 << a), ("1 mod 4 row", h, d, j, vj, a)
                    rows[1] += 1
                else:
                    assert vj > (1 << a), ("3 mod 4 row", h, d, j, vj, a)
                    rows[2] += 1
print("    j even      v = 0        (Lucas: C(h-2,j) odd exactly for j even) : %d layers" % rows[0])
print("    j = 1 mod 4 v = 2^{v2 d} (Theorem 41 + (c)) -- SAFE, ceiling h/2   : %d layers" % rows[1])
print("    j = 3 mod 4 v > 2^{v2 d} (Theorem 41), no ceiling -- the open row  : %d layers" % rows[2])

# ----------------- the b = 1 corner column, where section 120's domination is silent
print("    of which corner (h divides d(j+1)) and newly closed:")
for k, ns in ((3, None), (4, 100), (5, 20), (6, 4)):
    h = 1 << k
    d = h >> 1                       # b = 1 and a + b >= k force a = k-1, i.e. d = h/2
    assert v2(d) + 1 >= k and (d * 2) % h == 0
    V = [c for c in range(h) if c not in (0, d)]
    jj = [j for j in range(1, h - 2) if j % 4 == 1]
    secs = sections(V, ns)
    for pat in secs:
        x = dict(zip(V, pat))
        P = recpoly([c + h * x[c] for c in V], h)
        for j in jj:
            assert val(P[j], h) == (h >> 1), ("corner column", h, d, j)
    print("        h = %-3d d = h/2 = %-3d : %6d sections x %2d layers, all v = h/2 = %d"
          % (h, d, len(secs), len(jj), h >> 1))
print("        h = 16  d = 8       :  16384 sections x  4 layers (exhaustive, explore184) "
      "212992 interior records, none zero")

# --------------------------------------- (e) one term per level of descent
print("(e) the measured law of section 125 is one term per level of descent")
for k in (3, 4, 5, 6, 20):
    for a in range(k):
        for b in range(k):
            if a + b < k:
                assert (1 << a) * ((1 << b) - 1) == sum(1 << (a + p) for p in range(b))
print("    2^a (2^b - 1) = sum_{p<b} 2^{a+p} for every non-corner (a,b) up to k = 20;")
print("    b = 1 is one level and is always available -- which is why row 1 mod 4 closes.")

# ------------------------------------------------------------ (f) the accounting
print("(f) what each mechanism closes, and what is left")


def census(k):
    """Counts by (a,b) class -- no pair is ever enumerated."""
    h = 1 << k
    D = {a: h >> (a + 1) for a in range(k)}       # #{d in [1,h)   : v2 d     = a}
    N = {0: h // 2 - 2}                           # #{j in [1,h-3] : v2 (j+1) = b}
    for b in range(1, k):
        N[b] = h >> (b + 1)
    assert sum(D.values()) == h - 1 and sum(N.values()) == h - 3
    tot = (h - 1) * (h - 3)
    corner = sum(D[a] * N[b] for a in D for b in N if a + b >= k)
    col1 = sum(D[a] * N[b] for a in D for b in N if a + b >= k and b == 1)
    j3 = sum(D[a] for a in D if a + 2 >= k)       # the single layer j = 3 has b = 2
    return h, tot, corner, col1, j3, corner - col1 - j3


for k in (3, 4, 5, 6, 10, 20):
    h, tot, corner, col1, j3, op = census(k)
    assert col1 == (h >> 2) and j3 == 3
    print("    h = 2^%-2d pairs %14d | corner %10d | closed here %8d | safety(3) %d"
          " | OPEN %10d = %.6f%%" % (k, tot, corner, col1, j3, op, 100 * op / tot))
assert census(3)[5] == 0
print("    at h = 8 the open set is EMPTY: the wall-pair problem is closed at conductor 16.")

print()
print("PASS  ns1003cn_ladder.py")
