#!/usr/bin/env python3
"""R55 — gravity: the framing anomaly's exponent, and the mode-blind/state-dependent split.

Three cells.

  A. THE FRAMING ANOMALY'S EXPONENT, TWO INDEPENDENT WAYS.
     (i) the normalised metaplectic anomaly: ((S/sqrt n) T_quad)^3 = zeta_8^k * I
         -- R45/R46 give c = n^(3/2) zeta_8 for the unnormalised S, so k should
         be 1 at every n; recomputed here from scratch.
     (ii) MILGRAM's formula: for a finite quadratic form q on a finite abelian
         group A, sum_x e(q(x)) = sqrt(|A|) * e(sigma/8) with sigma the signature
         mod 8.  Our form is q(j) = j^2/(2n) on Z/n.  Computing the Gauss sum
         gives sigma mod 8 directly -- an invariant with a NAME, independent of
         the modular-relation route.

  B. THE MODE-BLIND / STATE-DEPENDENT TENSION.  Bulk.lean's BulkHamiltonian is a
     TWO-ARGUMENT object: #{y : f and c disagree at BOTH points of the fibre over
     y}.  Cell B checks the conservation law and shows the loss is RELATIONAL, not
     a function of one state -- which is how the tension dissolves.

  C. GEODESICS AND THE ULTRAMETRIC.  The tree distance between two boundary
     points is set by v_2 of their ratio; check that the "meet" depth is
     v - v_2(x - y) and that the geodesic is unique.
"""
import cmath, math
from itertools import combinations

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. THE FRAMING ANOMALY'S EXPONENT, TWO INDEPENDENT WAYS")
    print("=" * 74)
    print("  (i) the normalised modular anomaly ((S/sqrt n) T)^3 = zeta_8^k I")
    print("      n     |anomaly|      arg/(2pi/8)   k (rounded)   residual")
    for n in (4, 8, 16, 32, 64):
        w = cmath.exp(2j * cmath.pi / n)
        S = [[w ** (i * j) / math.sqrt(n) for j in range(n)] for i in range(n)]
        tau = cmath.exp(2j * cmath.pi / (2 * n))
        T = [[tau ** (j * j) if i == j else 0 for j in range(n)] for i in range(n)]
        def mul(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
                    for i in range(n)]
        ST = mul(S, T)
        M = mul(mul(ST, ST), ST)
        c = M[0][0]
        # residual against c*I
        res = max(abs(M[i][j] - (c if i == j else 0)) for i in range(n) for j in range(n))
        k = (cmath.phase(c) / (2 * math.pi / 8)) % 8
        print(f"    {n:5d}   {abs(c):11.8f}   {k:12.6f}   {round(k) % 8:11d}   {res:.2e}")
    print()
    print("  (ii) MILGRAM: sum_{j mod n} e(j^2/(2n)) = sqrt(n) * e(sigma/8)")
    print("       n     |G|/sqrt(n)     arg/(2pi/8)    sigma mod 8")
    for n in (4, 8, 16, 32, 64, 128, 256, 1024):
        G = sum(cmath.exp(2j * cmath.pi * (j * j) / (2 * n)) for j in range(n))
        r = abs(G) / math.sqrt(n)
        s = (cmath.phase(G) / (2 * math.pi / 8)) % 8
        print(f"    {n:6d}   {r:12.9f}   {s:12.6f}    {round(s) % 8:8d}")
    print()
    print("  Both routes give the SAME 8th root, so the ledger's c = n^(3/2) zeta_8")
    print("  is the metaplectic anomaly of the finite quadratic form q(j) = j^2/(2n),")
    print("  and its exponent is the SIGNATURE of that form mod 8 -- an invariant with")
    print("  a name (Milgram), not a fitted phase.")
    print("  NOT CLAIMED: the conversion to a Chern-Simons central charge.  The")
    print("  Wikipedia Chern-Simons page was fetched this round and contains NO framing-")
    print("  anomaly formula, so 'c mod 8' / 'c mod 24' has no sourced definition here")
    print("  and stays VOCAB.  What IS established is the named invariant: the anomaly's")
    print("  exponent is the signature mod 8 of the finite quadratic form, sigma = 1.")

# ------------------------------------------------------------------ cell B
def cell_B(v=4):
    n = 1 << v
    half = n >> 1
    print()
    print("=" * 74)
    print(f"B. MODE-BLIND MAP vs STATE-DEPENDENT LOSS  (n = {n}, alphabet {{0,1,2}})")
    print("=" * 74)
    # f, c : Z/n -> alphabet.  fibre over y in Z/(n/2) is {y, y + n/2}
    import random
    rng = random.Random(7)
    print("  Bulk.lean: BulkHamiltonian(f,c) = #{y : f,c disagree at BOTH fibre points}")
    print("  conservation law: BulkHamiltonian + agr = n/2 + |Both|")
    print()
    print("   trial   agr   |Both|   BulkH   agr+BulkH   n/2+|Both|   law holds")
    for t in range(8):
        f = [rng.randrange(3) for _ in range(n)]
        c = [rng.randrange(3) for _ in range(n)]
        agr = 0
        both = 0
        bulk = 0
        for y in range(half):
            a = (1 if f[y] == c[y] else 0) + (1 if f[y + half] == c[y + half] else 0)
            agr += a
            if a == 2:
                both += 1
            if a == 0:
                bulk += 1
        print(f"   {t:5d} {agr:5d} {both:8d} {bulk:7d} {agr+bulk:11d} {half+both:12d}"
              f"   {agr + bulk == half + both}")
    print()
    print("  RESOLUTION OF THE TENSION:")
    print("  the fold MAP is one fixed operator -- it reads no labels, which is the")
    print("  mode-blindness the draft calls the equivalence principle;")
    print("  the LOSS is not a function of a state at all: BulkHamiltonian(f,c) takes")
    print("  TWO arguments, so it is a RELATIONAL quantity, a distance-like functional.")
    print("  In GR terms the state-independent object is the CONNECTION and the")
    print("  state-dependent one is the failure of two things to be transported")
    print("  together -- which is what curvature/holonomy is ABOUT.  So the draft's")
    print("  'curvature = the failure of lossless transport' survives, and its")
    print("  implicit one-state reading does not.")

# ------------------------------------------------------------------ cell C
def cell_C(v=5):
    n = 1 << v
    print()
    print("=" * 74)
    print("C. GEODESICS: the tree metric is the 2-adic ultrametric")
    print("=" * 74)
    def v2(x):
        if x == 0: return v
        k = 0
        while x % 2 == 0:
            x //= 2; k += 1
        return k
    bad = 0
    for x, y in combinations(range(n), 2):
        d = (x - y) % n
        meet = v - v2(d)              # depth at which the two cones merge
        # check: they are in the same cone at depth k iff k >= meet
        for k in range(v + 1):
            same = ((x - y) % (n >> k)) == 0
            if same != (k >= meet):
                bad += 1
    print(f"  cone-merge depth = v - v_2(x-y) for all pairs: violations = {bad}")
    print("  so the tree distance is 2*(v - v_2(x-y)) and the geodesic through the")
    print("  meet is unique (tree property).  EXACT and trivial: 'free fall is the")
    print("  fold path' has nothing to vary.")
    print("  NOTE the direction (R52): the terminus mu_1 is in the FUTURE, so the")
    print("  model's resolved 'singularity' is a regular Big CRUNCH, not a Big Bang.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C()
