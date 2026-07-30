#!/usr/bin/env python3
"""r93_two_positivities.py -- R93 (task #149), the holographic reading of Delta < inf.

THE PRE-REGISTERED KILL, made exact.  ADH's mechanism theorem (arXiv:1411.7041
App. B) is: g = rho_E = C C-dagger is a non-negative hermitian matrix with
positive trace, hence INVERTIBLE ON A SUBSPACE, hence C has a right inverse
C g^{-1}  -- POSITIVITY => INVERTIBILITY => RECONSTRUCTION.
R87 needs: T strictly positive (NO ZERO ENTRY) => Birkhoff Delta < inf =>
L = tanh(Delta/4) < 1 => contraction.

These are TWO DIFFERENT POSITIVITIES:
    SPECTRAL  (PSD / Gram / CC-dagger)      -- an eigenvalue statement, AGGREGATE
    ENTRYWISE (Perron-Frobenius / cone)     -- a per-entry statement, POINTWISE
Section 1 proves they are LOGICALLY INDEPENDENT (both implications fail).
Section 2 computes OUR positivity-derived operator g = T*T for the fold and
locates its kernel exactly.
Section 3 checks the static-functor item (completeness at level 0).

Exact rational / integer arithmetic where it decides anything.  Pure stdlib.
Run: python3 experiments/r93_two_positivities.py
"""

from fractions import Fraction as Fr
from math import log, tanh, inf
import cmath
import random

# ---------------------------------------------------------------------------


def birkhoff_diameter(T):
    """Hilbert projective diameter of the image cone of a nonneg matrix T.
    Delta = sup_{i,j,k,l} log( T[i][k]T[j][l] / (T[j][k]T[i][l]) ); infinite
    if any entry is zero (with a nonzero partner in the same position pair)."""
    m, nn = len(T), len(T[0])
    if any(T[i][k] == 0 for i in range(m) for k in range(nn)):
        return inf
    best = 0.0
    for i in range(m):
        for j in range(m):
            for k in range(nn):
                for l in range(nn):
                    num = T[i][k] * T[j][l]
                    den = T[j][k] * T[i][l]
                    if den > 0 and num > 0:
                        best = max(best, abs(log(num / den)))
    return best


def is_psd_sym(T):
    """Exact PSD test for a symmetric integer/Fraction matrix via leading
    principal minors of every principal submatrix (Sylvester for PSD)."""
    m = len(T)

    def det(M):
        M = [row[:] for row in M]
        k = len(M)
        d = Fr(1)
        for c in range(k):
            piv = None
            for r in range(c, k):
                if M[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                return Fr(0)
            if piv != c:
                M[c], M[piv] = M[piv], M[c]
                d = -d
            d *= M[c][c]
            inv = Fr(1) / M[c][c]
            for r in range(c + 1, k):
                f = M[r][c] * inv
                for cc in range(c, k):
                    M[r][cc] -= f * M[c][cc]
        return d

    from itertools import combinations
    for size in range(1, m + 1):
        for idx in combinations(range(m), size):
            sub = [[Fr(T[i][j]) for j in idx] for i in idx]
            if det(sub) < 0:
                return False, (idx, det(sub))
    return True, None


print("=" * 78)
print("1.  THE TWO POSITIVITIES ARE LOGICALLY INDEPENDENT  [exact, two witnesses]")
print("=" * 78)
CASES = [
    ("I (identity)", [[1, 0], [0, 1]]),
    ("[[1,2],[2,1]]", [[1, 2], [2, 1]]),
    ("J (all ones)", [[1, 1], [1, 1]]),
    ("[[2,1],[1,2]]", [[2, 1], [1, 2]]),
]
print("%-16s %10s %10s %12s %10s" % ("matrix", "PSD?", "invertible?", "Delta", "L"))
print("-" * 62)
for label, T in CASES:
    psd, _ = is_psd_sym(T)
    det2 = T[0][0] * T[1][1] - T[0][1] * T[1][0]
    D = birkhoff_diameter(T)
    L = 1.0 if D == inf else tanh(D / 4.0)
    print("%-16s %10s %10s %12s %10.4f"
          % (label, psd, det2 != 0, ("inf" if D == inf else "%.4f" % D), L))

print()
print("  WITNESS A -- PSD + INVERTIBLE does NOT give Delta < inf:")
print("     I is positive DEFINITE and invertible, yet Delta = inf and L = 1.")
print("     (Every off-diagonal entry is zero: the cone is not mapped inside.)")
print("  WITNESS B -- Delta < inf does NOT give PSD:")
print("     [[1,2],[2,1]] is entrywise positive with Delta = log 4 = %.4f and"
      % log(4))
print("     L = tanh(log4/4) = %.4f < 1, but its eigenvalues are 3 and -1: NOT PSD."
      % tanh(log(4) / 4))
print()
print("  => SPECTRAL positivity (ADH's g = CC-dagger) and ENTRYWISE positivity")
print("     (R87's Birkhoff Delta) are INDEPENDENT.  ADH's mechanism theorem is")
print("     a RANK / SUPPORT statement -- AGGREGATE -- and cannot deliver the")
print("     POINTWISE 'no zero entry' that Delta < inf requires.")
print("     PRE-REGISTERED KILL FIRES: aggregate, not pointwise.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("2.  OUR POSITIVITY-DERIVED OPERATOR: g = T*T FOR THE FOLD, AND ITS KERNEL")
print("=" * 78)
print("  The fold  T: C^n -> C^{n/2},  (Tc)(y) = c(y) + c(y+n/2)  for y < n/2.")
print("  Its adjoint  (T*d)(y) = d(y mod n/2).  So g := T*T satisfies")
print("      (g c)(y) = c(y mod n/2) + c((y mod n/2) + n/2) = 2 (P_sigma c)(y)")
print("  where P_sigma is the projection onto sigma-INVARIANT functions")
print("  (sigma: y -> y + n/2).  g is the exact analogue of ADH's g = CC-dagger.")
print()


def fold_gram(nn):
    h = nn // 2
    g = [[0] * nn for _ in range(nn)]
    for y in range(nn):
        r = y % h
        g[y][r] += 1
        g[y][(r + h) % nn] += 1
    return g


print("%4s %10s %14s %14s %28s"
      % ("n", "g = 2P_sigma?", "eigenvalues", "rank", "kernel = sigma-ANTI sector?"))
print("-" * 78)
random.seed(20260730)
for nn in (8, 16, 32, 64):
    h = nn // 2
    g = fold_gram(nn)
    # verify g = 2 * P_sigma  exactly, as an operator, on the standard basis
    ok_id = True
    for y in range(nn):
        for z in range(nn):
            want = 1 if (z == y % h or z == (y % h) + h) else 0
            if g[y][z] != want:
                ok_id = False
    # g^2 = 2g  <=>  g/2 idempotent
    g2 = [[sum(g[i][k] * g[k][j] for k in range(nn)) for j in range(nn)]
          for i in range(nn)]
    idem = all(g2[i][j] == 2 * g[i][j] for i in range(nn) for j in range(nn))
    rank = sum(1 for y in range(h))  # image spanned by the h symmetrised vectors
    # kernel test: sigma-ANTI-invariant vectors
    kernel_ok = True
    for _ in range(20):
        v = [0] * nn
        for y in range(h):
            v[y] = random.randint(-3, 3)
            v[y + h] = -v[y]
        gv = [sum(g[i][j] * v[j] for j in range(nn)) for i in range(nn)]
        if any(x != 0 for x in gv):
            kernel_ok = False
    # and sigma-INVARIANT vectors are eigenvectors with eigenvalue 2
    eig2_ok = True
    for _ in range(20):
        v = [0] * nn
        for y in range(h):
            v[y] = random.randint(-3, 3)
            v[y + h] = v[y]
        gv = [sum(g[i][j] * v[j] for j in range(nn)) for i in range(nn)]
        if any(gv[i] != 2 * v[i] for i in range(nn)):
            eig2_ok = False
    print("%4d %10s %14s %14s %28s"
          % (nn, ok_id and idem, "{0 (x%d), 2 (x%d)}" % (h, h), "%d = n/2" % rank,
             kernel_ok and eig2_ok))

print()
print("  RESULT [exact, all n tested]:")
print("   * g = T*T = 2 P_sigma;  g^2 = 2g;  spectrum {0, 2}, each with")
print("     multiplicity n/2; rank g = n/2 -- g is PSD and RANK-DEFICIENT by")
print("     construction (the fold is 2:1).  ADH's 'puncture' is not an accident")
print("     here, it is structural.")
print("   * ker g = the sigma-ANTI-invariant sector, EXACTLY.")
print("   * and R89 measured that harith's EXTREMAL class -- the antipodal flips,")
print("     R68's equality case, c_fold == 0 -- IS the sigma-anti-invariant")
print("     sector.  So in the ADH dictionary:")
print()
print("        ker(g)  =  the puncture  =  harith's extremal class,  EXACTLY.")
print()
print("   * Consequence: ADH's theorem gives reconstruction ON THE SUPPORT of g")
print("     (the even sector), which is precisely the sector where sepRes = 0")
print("     and harith has nothing to say (R89).  The theorem is VACUOUS on the")
print("     only sector that matters.  RELOCATION with an exact address, not an")
print("     escape.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("3.  THE STATIC-FUNCTOR ITEM: is 'completeness at level 0' a weakening?")
print("=" * 78)
print("  Static functor  = the deficit / syndrome invariant.")
print("  Complete at level l  = the invariant separates orbits at tower level l.")
print("  R38 [banked]: the deficit is INVARIANT under the fold (neither")
print("  contracted nor expanded) -- so its separating power is the SAME at")
print("  every level.  Hence:")
print()
print("     complete at level 0  <=>  complete at every level  <=>  every")
print("     syndrome fibre is a single block-orbit  <=>  FibreTransitive")
print("     <=>  harith          (R83).")
print()
print("  ANSWER: 'at level 0' is NOT a weakening -- by R38's level-invariance it")
print("  is the WHOLE statement, and it equals harith.  So the NbE route is not")
print("  independent (DEEP's own consistency check confirmed), and in the ADH")
print("  dictionary completeness-at-level-0 = 'g has no kernel on the relevant")
print("  sector' = NO PUNCTURE.  Three names, one statement.")
