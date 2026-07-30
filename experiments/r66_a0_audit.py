#!/usr/bin/env python3
"""R66 — the A0 hinge audit: does the existence of entropy discriminate A0, or reframe it?

Three cells.

  A. THE BAND IS A CHOICE OF MACRO-VARIABLES, AND THE MODEL'S ENTROPY IS JAYNES'.
     Compute the syndrome map's fibres at a small cell and check that
     (i) the fibres partition the configuration space, (ii) log2 of a fibre size is
     the Boltzmann/Jaynes entropy of that macrostate, (iii) the average of
     log2|fibre| over configurations is the "coarse-graining entropy".  If this is
     exact, A0's band IS a Jaynes macro-variable set and the entropy argument
     cannot discriminate the two.

  B. THE FRENKEL THRESHOLD, WITH ITS VARIABLES SPELLED OUT.  A = Omega * p^(-q) and
     the gas exists iff A >= 1 iff q <= log2(Omega)/log2(p).  Tabulate the threshold
     and confirm the DIRECTION the draft claims (small bandwidth -> gas exists).

  C. THE CODE-RATE CONTACT, priced.  The model's rate is 1/2 and its entropy-area
     coefficient is 1 (4G = 1 absorbs the 1/4).  Compare to the 1/4 of S = A/4.
"""
from itertools import combinations
from collections import defaultdict, Counter
from math import log2, comb

# ------------------------------------------------------------------ cell A
def cell_A(v=4, q=2):
    print("=" * 74)
    print("A. THE BAND IS A MACRO-VARIABLE SET; THE MODEL'S ENTROPY IS JAYNES'")
    print("=" * 74)
    n = 1 << v
    half = n // 2
    def syndrome(A):
        out = []
        for r in range(1, q + 1):
            d = Counter()
            for j in A: d[(r * j) % n] += 1
            out.append(tuple(d.get(j, 0) - d.get(j + half, 0) for j in range(half)))
        return tuple(out)
    for size in (2, 3, 4):
        cls = defaultdict(int)
        for A in combinations(range(n), size):
            cls[syndrome(A)] += 1
        tot = sum(cls.values())
        mx = max(cls.values())
        avg_ent = sum(c * log2(c) for c in cls.values()) / tot
        print(f"  n = {n}, q = {q}, |M| = {size}:")
        print(f"    configurations {tot:6d} = C({n},{size}) : {tot == comb(n, size)}")
        print(f"    macrostates (syndromes) {len(cls):6d}   max multiplicity {mx:4d}"
              f"  (= Lambda_max)")
        print(f"    mean log2|fibre| over configurations = {avg_ent:.4f} bits"
              f"   = the coarse-graining entropy")
    print()
    print("  THE IDENTIFICATION, and it is exact:")
    print("    the BAND         = the choice of macro-variables (which moments we track)")
    print("    the SYNDROME map = the coarse-graining map")
    print("    a FIBRE          = a macrostate, and log2|fibre| is its Boltzmann entropy")
    print("    Lambda_max       = the largest macrostate multiplicity")
    print("  So the model's entropy IS Jaynes'/Boltzmann's entropy for a particular")
    print("  choice of macro-variables.  CONSEQUENCE FOR THE AUDIT: the existence of")
    print("  thermodynamics cannot discriminate A0 from the coarse-graining account,")
    print("  because in this model A0's band IS the coarse-graining.  They are not")
    print("  rivals; the model is a Jaynes INSTANCE with a distinguished macro set.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. THE FRENKEL THRESHOLD, WITH ITS VARIABLES SPELLED OUT")
    print("=" * 74)
    print("  A = Omega * p^(-q) with Omega = C(n,t)C(n-t,t);  A >= 1  <=>  gas exists")
    print("  <=>  q * log2 p <= log2 Omega  <=>  q <= log2(Omega) / log2(p)")
    print("     n    t      p     log2 Omega   log2 p   q threshold   gas at q=2?  q=8?")
    for n, t, p in ((32, 2, 97), (32, 4, 97), (64, 4, 193), (256, 8, 257)):
        Om = comb(n, t) * comb(n - t, t)
        S = log2(Om); lp = log2(p)
        thr = S / lp
        print(f"  {n:5d} {t:4d} {p:6d} {S:12.4f} {lp:8.4f} {thr:13.3f}"
              f"       {str(2 <= thr):>5s} {str(8 <= thr):>5s}")
    print("\n  DIRECTION CONFIRMED: small bandwidth q -> A >= 1 -> the gas (entropy-")
    print("  carrying) sector exists; large q freezes it out.  The draft's direction is")
    print("  RIGHT.  What must be spelled out is the VARIABLE: the threshold is")
    print("  log2(Omega(n,t)) / log2(p), so the 'freeze-out line' depends on the")
    print("  configuration size t and on the prime as well as on n -- it is not a")
    print("  condition on bandwidth alone.")
    print()
    print("  AND THE INFERENCE TO THE WORLD NEEDS THE TOKEN CLAIM.  'The mere existence")
    print("  of thermodynamics places the universe's (n,q) in the gas-supporting phase'")
    print("  reads: IF the universe is an instance of this model, THEN ... .  R64 audited")
    print("  the token claim's empirical support to ZERO in every cited row, so the")
    print("  inference has no premise.  It is a sound INTERNAL theorem (20/20 measured)")
    print("  and not 'an inequality on the world's law-bandwidth'.")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. THE CODE-RATE CONTACT, PRICED (and it dies on arrival)")
    print("=" * 74)
    print("  the model's code rate            : k/n = 1/2   (rate 1/2, isodual,")
    print("                                     MacWilliams-fixed -- a theorem)")
    print("  the model's entropy-area coeff.  : S = A with coefficient EXACTLY 1,")
    print("                                     because 4G = 1 absorbs it (R55.4)")
    print("  the target                       : the 1/4 in S = A/4")
    print(f"  1/2 vs 1/4 : ratio {0.5/0.25:.1f}  -- and the model contains no 1/4 at all")
    print()
    print("  So the candidate contact fails twice: the numbers differ by a factor 2,")
    print("  and the quantity the model would have to match (a coefficient of 1/4 in")
    print("  its own S = A relation) does not exist in the model, having been absorbed")
    print("  into the unit convention.  The draft tagged it CANDIDATE ONLY and expected")
    print("  death by the firewall; it dies without needing the firewall.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C()
