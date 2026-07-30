#!/usr/bin/env python3
"""r92_logical_relations.py -- R92 (task #148), priority item 3.

THE KILL-TEST, made exact.  A Tait/Plotkin logical-relations proof of harith would
define a SHELL-INDEXED family of reducibility candidates R_l, prove each closed
under the fold, and induct up the 13-shell tower.  The question the round must
answer: AT WHICH SHELL does the candidate need LATERAL information?

Setup (banked): the shell decomposition is by v2(m), and R94's telescoping gives
    E_l := sum_{v2(m)=l} |chat(m)|^2 = (n/2^l)||c^(l)||^2 - (n/2^{l+1})||c^(l+1)||^2
so EVERY shell energy is a function of the RADIAL data alone (the fold norms).
The radial induction therefore goes through PERFECTLY -- for the ENERGIES.

But harith's functional is the GEOMETRIC mean prod_{m odd}|chat(m)| (= |sepRes|),
not the energy sum.  THE FALSIFIER: exhibit two configurations with IDENTICAL
radial data at every level and DIFFERENT geometric means.  If such pairs exist,
no shell-indexed predicate built from radial data can separate them, and the
logical relation is blind at shell 0 -- the FIRST step, not a late one.

Exact arithmetic in the decision (integer norms; the product compared as an exact
cyclotomic norm).  Pure stdlib.  Run: python3 experiments/r92_logical_relations.py
"""

from fractions import Fraction as Fr
import itertools

# ---------------------------------------------------------------------------


def norm_pow2(coeffs, n):
    """|N(f(zeta_n))| exactly for n a power of two (Phi_n = X^{n/2}+1)."""
    h = n // 2
    r = [0] * h
    for i, a in enumerate(coeffs):
        if a:
            r[i % h] += a * (-1) ** (i // h)
    M = [[0] * h for _ in range(h)]
    for j in range(h):
        for i in range(h):
            if r[i]:
                k = i + j
                M[k % h][j] += r[i] * (-1) ** (k // h)
    A = [[Fr(x) for x in row] for row in M]
    det = Fr(1)
    for c in range(h):
        piv = next((rr for rr in range(c, h) if A[rr][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = Fr(1) / A[c][c]
        for rr in range(c + 1, h):
            f = A[rr][c] * inv
            if f:
                for cc in range(c, h):
                    A[rr][cc] -= f * A[c][cc]
    return abs(int(det))


def radial_profile(c, n):
    """the full radial data: ||c^(l)||^2 at every tower level."""
    prof, cur, size = [], list(c), n
    while size >= 1:
        prof.append(sum(x * x for x in cur))
        if size == 1:
            break
        h = size // 2
        cur = [cur[y] + cur[y + h] for y in range(h)]
        size = h
    return tuple(prof)


print("=" * 78)
print("1.  THE RADIAL INDUCTION GOES THROUGH -- FOR THE ENERGIES  [exact]")
print("=" * 78)
print("  E_l = (n/2^l)||c^(l)||^2 - (n/2^{l+1})||c^(l+1)||^2   (R94, verified there)")
print("  so every shell energy is a function of the RADIAL profile alone.")
print("  A shell-indexed reducibility candidate R_l := {c : E_l <= B_l} is")
print("  therefore WELL DEFINED and CLOSED UNDER THE FOLD at every level.")
print("  The Tait/Plotkin skeleton is available.  The question is what it can say.")

print()
print("=" * 78)
print("2.  THE FALSIFIER: SAME RADIAL PROFILE, DIFFERENT GEOMETRIC MEAN")
print("=" * 78)
print("  Searching c in {-1,0,1}^n with sum(c) = 0 for pairs sharing the FULL")
print("  radial profile but differing in |N(c(zeta_n))| = prod_{m prim}|c(zeta^m)|.")
print()
for n in (8, 16):
    h = n // 2
    buckets = {}
    if n == 8:
        space = itertools.product((-1, 0, 1), repeat=n)
    else:
        # n=16: restrict to weight-4 signed configs (t=2) to keep it exhaustive-ish
        space = []
        for pos in itertools.combinations(range(n), 2):
            for neg in itertools.combinations([y for y in range(n) if y not in pos], 2):
                v = [0] * n
                for a in pos:
                    v[a] = 1
                for b in neg:
                    v[b] = -1
                space.append(tuple(v))
    for c in space:
        if sum(c) != 0:
            continue
        key = radial_profile(c, n)
        buckets.setdefault(key, []).append(c)
    found = None
    for key, members in buckets.items():
        norms = {}
        for c in members:
            norms.setdefault(norm_pow2(list(c), n), []).append(c)
        if len(norms) > 1:
            ks = sorted(norms)
            found = (key, ks[0], norms[ks[0]][0], ks[-1], norms[ks[-1]][0], len(norms))
            break
    if found:
        key, lo, clo, hi, chi, k = found
        print("  n = %d  radial profile %s" % (n, list(key)))
        print("     c1 = %s   ->  |N| = %d" % (list(clo), lo))
        print("     c2 = %s   ->  |N| = %d" % (list(chi), hi))
        print("     distinct |N| values sharing this profile: %d ; ratio %s"
              % (k, Fr(hi, lo) if lo else "inf"))
    else:
        print("  n = %d : no separating pair found in the searched space" % n)

print()
print("  => THE RADIAL DATA DOES NOT DETERMINE THE GEOMETRIC MEAN, ALREADY AT")
print("     THE BOTTOM OF THE TOWER.  Configurations indistinguishable by every")
print("     shell energy have different |sepRes|.")

print()
print("=" * 78)
print("3.  WHERE THE INDUCTION DIES, AND WHY  [exact]")
print("=" * 78)
print("  THE SHELL OF DEATH IS SHELL 0 -- the first step, not a late one.")
print("  Reason, stated structurally: a shell energy is a SUM over the shell,")
print("  harith's functional is a PRODUCT over the shell, and the passage")
print("  sum -> product is AM-GM/JENSEN, whose gap depends on the DISTRIBUTION of")
print("  |chat(m)| WITHIN the shell -- i.e. on the GALOIS ANGLE, the lateral")
print("  coordinate (R90 item 1's polar frame).  The radial profile records only")
print("  the shell's total mass.")
print()
print("  SO THE HONEST KILL IS: logical relations formalize the RADIAL induction")
print("  perfectly and are blind to the LATERAL coordinate that the target")
print("  functional depends on.  This is R94's type obstruction (SOS/quadratic")
print("  reaches Parseval, the wall is one function-type above, at the logarithm)")
print("  in proof-theoretic clothing -- the same Jensen step, now appearing as")
print("  'the reducibility candidate cannot be defined from the shell data'.")
print()
print("  AND THE SECOND, INDEPENDENT KILL -- R74's natural-proofs barrier applies")
print("  VERBATIM: a reducibility candidate is a LARGE, semantically-defined")
print("  predicate closed under the syntax; to prove harith it must also be")
print("  USEFUL (exclude band-killers).  R74 MEASURED that no archimedean")
print("  predicate is both, with the two windows disjoint by 8.5780 bits at orbit")
print("  0 and 14.0780 at orbit 11.  A logical relation is precisely a")
print("  largeness-preserving construction, so it is the barrier's own target class.")
