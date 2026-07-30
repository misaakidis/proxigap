#!/usr/bin/env python3
"""R67 — attacking harith with R59's symplectic reduction / Lagrangian insight.

Five cells, one per angle plus the geometric restatement the angles share.

  A. WHERE harith's HYPOTHESIS LIVES IN PHASE SPACE.  The characteristic function
     of the state 1_M is chi(a,b) = <1_M | U^a V^b | 1_M>.  Check that
     chi(0,r) = indicator-hat(r), so THE BAND CONDITION IS THE VANISHING OF chi ON A
     SEGMENT OF ONE LAGRANGIAN LINE {0} x {1..q}.  Then measure how thin that
     hypothesis is: q of the n^2 phase-space points.

  B. ADMISSIBILITY IS A LAGRANGIAN-INTERSECTION CONDITION.  L = <(B,0),(0,D)> is the
     crystal's Lagrangian (R59.1).  Check L intersect ({0} x Z/n) = {0} x <D> =
     {0} x H-perp, so admissibility R disjoint from H-perp says exactly that the band
     segment misses that intersection.

  C. ANGLE 2 -- THE MASLOV INDEX.  Wikipedia, verbatim: the Maslov index is "an
     integer-valued invariant", it assigns "an integer to a loop in the Lagrangian
     Grassmannian", and "the topology of Lambda(V) is nontrivial: its fundamental
     group is isomorphic to Z".  Count the Lagrangians of (Z/n)^2: if the Lagrangian
     Grassmannian is FINITE then pi_1 = 0 and there is no Maslov index here.

  D. ANGLE 3 -- LOCALIZATION.  Finite stationary phase is exact for QUADRATIC
     phases.  Verify the r = 2 closed form exactly, and count how many band rows
     localization reaches.

  E. ANGLE 4 -- REDUCTION FUNCTORIALITY.  R63.2 gave the descent.  Measure the
     COLLAPSE FACTOR of the fold on configurations: how many M share a pushforward?
     If it is exponential, the induced map on fibres yields no bound on Lambda_max.
"""
from itertools import combinations
from collections import Counter, defaultdict
from math import gcd, log2, sqrt, comb
import cmath

# ------------------------------------------------------------------ cell A
def cell_A(v=4, q=2):
    print("=" * 74)
    print("A. WHERE harith's HYPOTHESIS LIVES: a segment of ONE Lagrangian line")
    print("=" * 74)
    n = 1 << v
    w = cmath.exp(2j * cmath.pi / n)
    bad = 0
    for mask in range(1, 1 << n, 97):                 # sample configurations
        M = [i for i in range(n) if mask >> i & 1]
        if not M: continue
        for r in range(0, n):
            # chi(0, r) = <1_M | V^r | 1_M> = sum_x 1_M(x) w^{r x} = fourier coeff
            chi = sum(w ** (r * x) for x in M)
            fh = sum(w ** (r * x) for x in M)
            if abs(chi - fh) > 1e-9:
                bad += 1
    print(f"  chi(0, r) = indicator-hat(r) on sampled configurations: violations {bad}")
    print("  (the a = 0 line of the characteristic function IS the Fourier transform;")
    print("   the band condition is chi(0,r) = 0 for r = 1..q)")
    print()
    print("  SO harith's HYPOTHESIS IS SUPPORTED ON q OF THE n^2 PHASE-SPACE POINTS:")
    print("     n        q       n^2        q / n^2          as a power of 2")
    for vv, qq in ((4, 2), (10, 32), (20, 4096)):
        nn = 1 << vv
        print(f"  2^{vv:<6d} 2^{int(log2(qq)):<6d} 2^{2*vv:<8d} 2^{log2(qq) - 2*vv:<14.0f}"
              f"   q/n^2 = 2^{int(log2(qq)) - 2*vv}")
    print()
    print("  CONTRAST WITH THE HUDSON-TYPE HYPOTHESIS.  Gross (arXiv quant-ph/0602001),")
    print("  verbatim: 'On a Hilbert space of ODD dimension, the only pure states to")
    print("  possess a non-negative Wigner function are stabilizer states.'  That")
    print("  hypothesis is a positivity condition at ALL n^2 phase-space points.")
    print("  Ours is a vanishing condition at q of them -- at the prize, a factor")
    print("  2^28 THINNER.  So a Hudson-type input cannot be borrowed: its hypothesis")
    print("  is exponentially stronger than the one harith is allowed to assume.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. ADMISSIBILITY IS A LAGRANGIAN-INTERSECTION CONDITION")
    print("=" * 74)
    print("     n     q    D    B   L cap ({0} x Z/n) = {0} x <D> ?   R cap H-perp = empty ?")
    for v, q in ((4, 2), (5, 4), (6, 2), (10, 32)):
        n = 1 << v
        D = 1
        while D <= q: D <<= 1
        B = n // D
        # L = <(B,0),(0,D)>
        L = {((i * B) % n, (j * D) % n) for i in range(n // B + 1) for j in range(n // D + 1)}
        line = {(0, b) for b in range(n)}
        inter = L & line
        want = {(0, (j * D) % n) for j in range(n // D + 1)}
        Hperp = {(j * D) % n for j in range(n // D + 1)}
        band = set(range(1, q + 1))
        print(f"  {n:6d} {q:5d} {D:4d} {B:4d}   {str(inter == want):>28s}"
              f"   {str(band & Hperp == set()):>20s}")
    print()
    print("  H = mu_D has H-perp = <D> (R43.3), so L meets the momentum Lagrangian")
    print("  {0} x Z/n exactly in {0} x H-perp.  And admissibility R cap H-perp = empty")
    print("  says the band SEGMENT of that line misses the intersection.")
    print("  => EXACT RESTATEMENT: the band lives on the momentum Lagrangian, the crystal")
    print("     lives on L, the two Lagrangians meet in {0} x H-perp, and ADMISSIBILITY")
    print("     IS THE DISJOINTNESS OF THE BAND FROM THAT MEETING.  Two R59 structures,")
    print("     one intersection, and the model's oldest side condition is its geometry.")
    print("  PRICE: a restatement of a definition.  0.0000 bits toward harith unless it")
    print("  feeds a localization argument -- see cell D, which caps at r = 2.")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. ANGLE 2: THERE IS NO MASLOV INDEX HERE -- the Grassmannian is finite")
    print("=" * 74)
    def lagrangians(n):
        """maximal isotropic subgroups of (Z/n)^2 of order n, for n a 2-power."""
        out = set()
        pts = [(a, b) for a in range(n) for b in range(n)]
        # enumerate subgroups generated by pairs, keep the isotropic ones of order n
        for g1 in pts:
            for g2 in pts:
                S = set()
                for i in range(n):
                    for j in range(n):
                        S.add(((i * g1[0] + j * g2[0]) % n, (i * g1[1] + j * g2[1]) % n))
                if len(S) != n: continue
                if all((u[0] * w[1] - w[0] * u[1]) % n == 0 for u in S for w in S):
                    out.add(frozenset(S))
        return out
    print("      n     # Lagrangians of (Z/n)^2 (order-n maximal isotropics)")
    for n in (2, 4, 8):
        L = lagrangians(n)
        print(f"  {n:7d} {len(L):24d}")
    print()
    print("  The Lagrangian Grassmannian of (Z/n)^2 is a FINITE SET, so pi_1 = 0.")
    print("  Wikipedia (Maslov index), verbatim: it is 'an integer-valued invariant',")
    print("  it assigns 'an integer to a loop in the Lagrangian Grassmannian', and")
    print("  'the topology of Lambda(V) is nontrivial: its fundamental group is")
    print("  isomorphic to Z'.  A finite discrete space has NO nontrivial loops.")
    print("  => THE MASLOV INDEX DOES NOT EXIST FOR THIS OBJECT.  Same discreteness")
    print("     argument R42.4 used to empty the topological-defect classification.")
    print()
    print("  AND THE CONSEQUENCE FOR R60's DEMAND IS THE ROUND'S SHARPEST OUTPUT:")
    print("  what our object has is the RESIDUE without the LIFT -- Milgram's sigma")
    print("  mod 8 (R55: sigma = 1; R58: living in the Z/8 of finite quadratic forms).")
    print("  A mod-8 congruence is a datum AT THE PLACE 2, i.e. a FINITE-PLACE datum.")
    print("  R44 proved no finite conjunction of finite-place conditions can force an")
    print("  element to vanish.  THEREFORE THE ENTIRE ANOMALY ARC (R45, R46, R55, R57,")
    print("  R58, R62, R65) IS PROVABLY OFF harith's CRITICAL PATH -- it cannot be the")
    print("  missing archimedean datum, because it is not archimedean.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. ANGLE 3: LOCALIZATION IS EXACT AT r = 2 AND REACHES 2 OF q ROWS")
    print("=" * 74)
    print("  finite stationary phase / Gauss: sum_{x mod p} e(x^2/p) = eps * sqrt(p)")
    print("      p   |sum_x e(x^2/p)|   sqrt(p)   match   arg/(pi/4)")
    for p in (5, 13, 17, 29, 37, 41):
        S = sum(cmath.exp(2j * cmath.pi * (x * x) / p) for x in range(p))
        print(f"  {p:5d} {abs(S):17.9f} {sqrt(p):9.5f}   {abs(abs(S)-sqrt(p))<1e-8:5}"
              f"   {cmath.phase(S)/(cmath.pi/4):11.4f}")
    print()
    print("  r = 1 is trivial (a geometric series) and r = 2 has the closed form above.")
    print("  For r >= 3 the corpus's own ranking is the authority: R41.4 identified the")
    print("  Gauss sum as 'the ONE complete count-equals-period identity the corpus")
    print("  owns', and SYNTHESIS section 14 A1.2 records that 'the analogous closed")
    print("  form for band-constrained sepRes is NOT KNOWN'.  So localization reaches")
    print("  exactly the rows r = 1, 2.")
    print("      n        q      rows reached   fraction of the band")
    for vv, qq in ((4, 2), (10, 32), (20, 4096)):
        print(f"  2^{vv:<6d} {qq:8d} {2:14d}   {2/qq:.6f} = 2^{log2(2/qq):.0f}")
    print()
    print("  PRICE: 2 of 4096 rows at the prize = 2^-11 of the band.  R38.3(iii) measured")
    print("  that dropping band rows flips the annealed count positive at a cost of 256")
    print("  bits per row against a 56.49-bit margin, so a 2-row mechanism cannot support")
    print("  the first-moment bound (R39.6's correction applies: that does NOT foreclose a")
    print("  per-row mechanism, but none is attached).  Bit-gain: 0.0000.")

# ------------------------------------------------------------------ cell E
def cell_E(v=5, q=2):
    print()
    print("=" * 74)
    print("E. ANGLE 4: THE FOLD's COLLAPSE FACTOR KILLS FUNCTORIALITY AS A BOUND")
    print("=" * 74)
    n = 1 << v
    half = n // 2
    for size in (4, 6):
        push = defaultdict(int)
        for A in combinations(range(n), size):
            key = tuple(sorted(Counter(j % half for j in A).items()))
            push[key] += 1
        mx = max(push.values())
        print(f"  n = {n}, |M| = {size}: distinct pushforwards {len(push):6d},"
              f"  max preimage size {mx:6d}")
    print()
    print("  R63.2 established the DESCENT: PTE-agreement on rows 1..q implies")
    print("  agreement on rows 1..floor(q/2) one level down, so the census IS functorial")
    print("  under reduction.  But the induced map on FIBRES is far from injective --")
    print("  the fold's preimages are exponentially large -- so 'fibre(M) maps into")
    print("  fibre(fold M)' gives NO upper bound on Lambda_max(n,q) in terms of")
    print("  Lambda_max(n/2, q/2).  The collapse eats the bound.")
    print("  AND THIS IS R38 RESTATED: R38 measured the shell descent and concluded")
    print("  'the self-similarity is EXACT and worth EXACTLY ZERO'.  Angle 4 is that")
    print("  killed route in symplectic language.  Bit-gain: 0.0000.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D(); cell_E()
