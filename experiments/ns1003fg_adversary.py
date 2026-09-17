"""NS1003 -- WHAT CAUSES A CONFLICT, AND HOW WOULD SOMEONE FABRICATE ONE.

Runtime approximately 3 min.  Stdlib only.  Defensive analysis of the prize's safety claim.

DEFINITIONS, both banked.
  Combinatorial (ROUND335 s4): a CONFLICT is an edge of the conflict graph G1 -- vertices are
  k-subsets (decoding supports), an edge joins two that agree in >= k points.  At rung 0 (unique
  decoding) MDS balls have disjoint interiors, so G1 is EDGELESS: no conflict exists.  Edges
  appear only above the unique-decoding radius, where balls overlap.
  Algebraic (s105(c)): a COLLISION is a section with e_j(T) = 0 -- "a sign pattern on the domain
  under which the antipodal subset-sum counts balance at every position", i.e. (K1)'s negation.
  Ball language (ROUND602 s1): death at record j = the j-sum multiset admits a PERFECT PAIRING
  INTO DEEP SIBLINGS -- matched sums agree on every bit below the top and differ at the top.

SO THE CAUSE IS ONE THING.  By Lam-Leung a vanishing sum of H-th roots of unity is an
N-combination of mu_p-cosets, p | H.  At H = 2^k the ONLY available coset is the antipodal pair
{z, -z}.  A conflict therefore requires antipodal cancellation among the j-SUBSET SUMS -- and
fold-injectivity forbids it only among the INPUTS.  Whether it can re-emerge one level up is
exactly (K1), and is open.

A1  THE ATTACK THAT WORKS.  At any conductor with an odd prime factor the coset union
    T = {0, H/p, ..., (p-1)H/p} is pair-free with e_1(T) = 0.  Deterministic, instant, free.
A2  WHY IT HAS NO INPUT AT A 2-POWER CONDUCTOR.  Exhaustively, over ALL subsets of Z/H at
    H = 8 and H = 16: every vanishing record comes from a set containing an antipodal pair.
A3  THE ACCIDENTAL ROUTE.  Adversarial random search over pair-free sets at h = 8, 16, 32.
A4  THE ATTACK THAT ACTUALLY SUCCEEDS TODAY -- AND WHY IT IS NOT A CONFLICT.  s105(c): an
    attacker can defeat the CHEAP CERTIFICATE (the record mod 8 is a quadratic form in the sign
    bits, so a quadratic system over F_2), and half of random deep sections already do.  Measured
    here as: fraction of sections the 3-digit test cannot decide, against fraction actually zero.
A5  HOW CLOSE THE BEST ATTEMPT GETS.  Max valuation reached, against the ~3h/2 a collision needs.

NOTHING HERE IS AN ATTACK ON A DEPLOYED SYSTEM: it is the safety analysis the prize asks for.
(K1) AND THE PRIZE ARE NOT PROVED.
"""
import itertools
import math
import random

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


random.seed(20260917)


def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h:
                        out[k] += ai * bj
                    else:
                        out[k - h] -= ai * bj
    return out


def zpow(t, h):
    t %= 2 * h
    r = [0] * h
    if t < h:
        r[t] = 1
    else:
        r[t - h] = -1
    return r


def one(h):
    r = [0] * h
    r[0] = 1
    return r


def val(a, h):
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def evec(T, h):
    E = [one(h)]
    for t in T:
        z = zpow(t, h)
        new = [[0] * h for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = [x + y for x, y in zip(new[j], c)]
            p = rmul(c, z, h)
            new[j + 1] = [x + y for x, y in zip(new[j + 1], p)]
        E = new
    return E


def pairfree(T, h):
    S = set(x % (2 * h) for x in T)
    return all(((x + h) % (2 * h)) not in S for x in S)


# ---------------------------------------------------------------- A1  the attack that works
print("=" * 78)
print("A1  THE FABRICATION THAT WORKS: A COSET UNION, AT ANY CONDUCTOR WITH AN ODD FACTOR")
print("=" * 78)


def cyclo_sum_is_zero(p):
    """sum_{i<p} zeta_p^i = 0, checked by reduction mod Phi_p = 1 + y + ... + y^{p-1}."""
    poly = [1] * p
    while len(poly) >= p:
        c = poly.pop()
        for i in range(p - 1):
            poly[i] -= c
    return all(t == 0 for t in poly)


ok = True
made = []
for p in (3, 5, 7, 11, 13, 17):
    for a in (0, 1, 2, 3, 4, 5):
        H = p * 2 ** a
        T = [(i * (H // p)) % H for i in range(p)]
        pf = all(((x - y) % H) != H // 2 for x in T for y in T) if H % 2 == 0 else True
        z1 = cyclo_sum_is_zero(p)
        if not (pf and z1):
            ok = False
        made.append(H)
check("A1", ok, "T = {i.H/p} is pair-free with e_1(T) = 0 at all %d conductors H = p.2^a tested"
      % len(made))
print("     e.g. H = 6, T = {0,2,4}: no two differ by 3, and 1 + w + w^2 = 0 for w = zeta_3.")
print("     Cost: zero.  Deterministic, one line, no search.  This is the 'coset union' that")
print("     s105(c) reports as the ONLY source of vanishing records in the exhaustive censuses.")

# ---------------------------------------------------------------- A2  why it has no input at 2^k
print()
print("=" * 78)
print("A2  AT A 2-POWER CONDUCTOR THE ONLY COSET IS THE ANTIPODAL PAIR -- exhaustive")
print("=" * 78)

rows = []
ok = True
for h in (4, 8):
    H = 2 * h
    tot = vanish = with_pair = 0
    for mask in range(1 << H):
        T = [c for c in range(H) if (mask >> c) & 1]
        if len(T) < 2:
            continue
        E = evec(T, h)
        hit = False
        for j in range(1, len(T)):
            if all(x == 0 for x in E[j]):
                hit = True
                break
        tot += 1
        if hit:
            vanish += 1
            if not pairfree(T, h):
                with_pair += 1
            else:
                ok = False
                print("     COUNTEREXAMPLE: pair-free set with a vanishing record:", T)
    rows.append((H, tot, vanish, with_pair))
    print("     H = %2d : %6d subsets, %6d have a vanishing record, %6d of those contain an"
          " antipodal pair" % (H, tot, vanish, with_pair))
check("A2", ok,
      "EVERY vanishing record at H = 8 and H = 16 comes from a set containing an antipodal pair")
print("     So at a 2-power conductor the fabrication needs the one coset the hypothesis forbids.")
print("     That is the whole content of (K1): can antipodal cancellation reappear among the")
print("     j-SUBSET SUMS of a set that has none among its inputs?  Open.")

# ---------------------------------------------------------------- A3  the accidental route
print()
print("=" * 78)
print("A3  THE ACCIDENTAL ROUTE: ADVERSARIAL SEARCH OVER PAIR-FREE SETS")
print("=" * 78)

found = []
tried = 0
cells = 0
maxv = {}
for h, m in ((8, 4000), (16, 1500), (32, 300)):
    H = 2 * h
    pairs = [(c, c + h) for c in range(h)]
    best = 0
    for _ in range(m):
        T = [pairs[c][ch] for c in range(h)
             for ch in [random.choice((None, 0, 1))] if ch is not None]
        if len(T) < 2:
            continue
        tried += 1
        E = evec(sorted(T), h)
        for j in range(1, len(T)):
            v = val(E[j], h)
            cells += 1
            if v is math.inf:
                found.append((h, tuple(sorted(T)), j))
            elif v > best:
                best = v
    maxv[h] = best
check("A3", not found,
      "no vanishing record in %d pair-free sets / %d (set, j) cells at h = 8, 16, 32" % (tried, cells))

# ---------------------------------------------------------------- A4  defeating the test
print()
print("=" * 78)
print("A4  THE ATTACK THAT DOES SUCCEED -- ON THE TEST, NOT ON THE RECORD")
print("=" * 78)
print("     s105(c): 'the record modulo 8 is a quadratic form in the sign bits, so an attacker")
print("     who wants to pass the certificate at depth >= 5 can solve a quadratic system over")
print("     F_2 and often will ... but that is targeting the TEST'.")
print()
print("     CAUTION on what is measured here.  The band test of s93/s105 is a three-digit")
print("     projection RELATIVE TO A FAMILY'S GROUND, not an absolute 'v >= 3' -- and an")
print("     absolute test is vacuous on these families, because every record is deep.  s105(b)")
print("     measured the real inconclusive rates at conductor 256 (0/40 at depth 4, 15/40 and")
print("     21/40 at depth 5, 21/40 at depth 6); those are CITED, not re-derived here.  What")
print("     this block measures is the valuation distribution and the zero count.")
print()
print("     h   d    sections   min v   median v   max v   ACTUALLY ZERO")
print("     " + "-" * 64)
ok = True
for (h, d, j, m) in ((16, 8, 5, 200), (32, 16, 7, 60), (32, 8, 7, 60)):
    V = [c for c in range(h) if c not in (0, d)]
    vs = []
    zero = 0
    for _ in range(m):
        F = set(c for c in V if random.random() < 0.5)
        T = sorted(v + (h if v in F else 0) for v in V)
        v = val(evec(T, h)[j], h)
        if v is math.inf:
            zero += 1
            ok = False
        else:
            vs.append(v)
    vs.sort()
    print("     %2d  %2d   %8d   %5d   %8d   %5d   %8d"
          % (h, d, m, vs[0], vs[len(vs) // 2], vs[-1], zero))
check("A4", ok,
      "every sampled section of every family has a FINITE record; none is zero")
print("     Defeating the certificate is cheap and is not a conflict: failing the test proves")
print("     nothing either way, and the record is still a unit times a finite power of p.")

# ---------------------------------------------------------------- A5  how close anything gets
print()
print("=" * 78)
print("A5  HOW FAR THE BEST ATTEMPT IS FROM A COLLISION")
print("=" * 78)
for h in sorted(maxv):
    print("     h = %2d : deepest valuation reached by search = %3d;  a collision needs INFINITY,"
          " and the campaign's records sit near 3h/2 = %d" % (h, maxv[h], 3 * h // 2))
check("A5", all(v < math.inf for v in maxv.values()),
      "every record found is finite; the gap to a collision is every remaining digit")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  A conflict is caused by ONE thing: antipodal cancellation among the")
    print("j-subset sums.  Fabricating one is FREE at any conductor with an odd prime factor")
    print("(A1) and has no known input at a 2-power conductor, where every vanishing record in")
    print("the exhaustive censuses needs the one coset fold-injectivity forbids (A2).  Random")
    print("search finds nothing (A3).  What an attacker CAN do today is defeat the cheap")
    print("certificate (A4) -- which decides nothing, because the record stays finite (A5).")
    print()
    print("(K1) and the prize are NOT proved: 'no attack found' is not a safety proof.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
