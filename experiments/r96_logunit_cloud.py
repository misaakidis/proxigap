#!/usr/bin/env python3
"""r96_logunit_cloud.py -- R96 (task #156), the log-unit-lattice guess.

lambda(c) := (log|c(zeta^m)|)_{m primitive} in R^{phi(n)}.  Sum_m lambda_m =
log|N(c(zeta))|.  Since c(zeta) is an algebraic INTEGER and (on the flip sector)
|N| >= 2^{phi(n)} by R94's integrality, the cloud lies in the CLOSED half-space
    Sum lambda  >=  phi(n) * log 2          (flip sector)
and touches the boundary exactly when 1_A(zeta) is a UNIT.
Dirichlet: Log(O_K^*) is a lattice IN THE SUM-ZERO SUBSPACE, so translation by it
preserves Sum lambda -- it is the symmetry of the norm level sets, and it is
ORTHOGONAL to the coordinate harith is about.  Computed exactly at n = 8, 16.
"""
import cmath, itertools
from fractions import Fraction as Fr
from math import log2


def norm_pow2(coeffs, n):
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


print("=" * 78)
print("THE CONFIGURATION CLOUD IN LOG SPACE, FLIP SECTOR  [exact]")
print("=" * 78)
for n in (8, 16):
    h = n // 2
    phin = h
    print("\n  n = %d :  phi(n) = %d ;  boundary hyperplane  Sum lambda = %d log 2"
          % (n, phin, phin))
    print("  %6s %-26s %10s %14s %10s"
          % ("t", "A (flip support)", "|Res|", "Sum lam / log2", "excess"))
    print("  " + "-" * 72)
    seen = {}
    for t in range(1, h + 1):
        best = None
        for A in itertools.combinations(range(h), t):
            c = [0] * n
            D = [0] * n
            for a in A:
                c[a] = 1
                c[a + h] = -1
                D[a] = 1
            R = norm_pow2(D, n)
            Nc = norm_pow2(c, n)
            assert Nc == (2 ** phin) * R, (n, A)
            if best is None or R < best[1]:
                best = (A, R, Nc)
        A, R, Nc = best
        print("  %6d %-26s %10d %14.4f %10.4f"
              % (t, str(list(A)), R, log2(Nc), log2(Nc) - phin))
        seen[t] = R
    print("  min excess over all t : %.4f  (attained iff |Res| = 1, i.e. a UNIT)"
          % min(log2(v) for v in seen.values()))

print()
print("=" * 78)
print("THE ORTHOGONALITY KILL  [exact, one line]")
print("=" * 78)
print("  Dirichlet: Log(O_K^*) is a lattice IN THE SUM-ZERO SUBSPACE (units have")
print("  norm +-1, so Sum Log|u^(m)| = 0).  Therefore:")
print("     * the log-unit lattice Lambda spans directions with Sum lambda = 0;")
print("     * harith's quantity is Sum lambda itself -- the coordinate ORTHOGONAL")
print("       to Lambda's entire span.")
print("  CDPR Thm 3.1 bounds ||b_j^dual||, a metric quantity INSIDE Lambda's span,")
print("  used for Babai round-off MODULO Lambda.  It is therefore EXACTLY BLIND to")
print("  Sum lambda: every CDPR statement is invariant under the translations that")
print("  preserve the quantity we need bounded.")
print("  => the pre-registered aggregate-vs-pointwise kill FIRES, in its sharpest")
print("     possible form: not 'the bound is too weak' but 'the bound lives in the")
print("     orthogonal complement of the question'.")
