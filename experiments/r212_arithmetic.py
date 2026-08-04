#!/usr/bin/env python3
"""R212 -- the arithmetic round: Dirichlet, QR, Chebotarev, Siegel."""
print("="*74); print("R212 -- ARITHMETIC ROUND: THE DERIVED NUMBERS"); print("="*74)

def phi_2v(v): return 1 << (v-1)

print("""
(d) CHEBOTAREV/DIRICHLET DENSITY -- THE COMPOSITION, STATED AS ONE.
    SOURCED: the density of primes in an arithmetic progression mod n is
    1/phi(n).  ARITHMETIC DONE HERE (the page does not write it out):
    phi(2^v) = 2^{v-1}, so the admissible density is 2^{-(v-1)}.
""")
print("     v      phi(2^v)        density 1/phi = 2^-(v-1)")
print("     "+"-"*54)
for v in (4,8,16,20,408):
    print(f"     {v:<6} 2^{v-1:<13} 2^-{v-1}")
print("""
    AT THE PRIZE (v = 20): DENSITY 2^-19.
    AT THE UNIVERSE PRIME (v = 408): DENSITY 2^-407.
    ADMISSIBILITY IS EXPONENTIALLY RARE AND THE RARITY IS A THEOREM.
    NOTE THE TYPE: this is a density among PRIMES, not a probability that
    any given instance is admissible, and it says nothing about WHERE the
    least admissible prime sits -- that is the least-prime-in-AP problem,
    Linnik-shaped, NOT FOUND IN THIS SCAN PASS and [OK]-fenced.
""")

print("""
(c) QR's SECOND SUPPLEMENT -- R207's UNCITED STEP, NOW ATTRIBUTED.
    SOURCED VERBATIM: (2|p) = +1 iff p = +-1 mod 8.
    R207's step: admissibility forces p = 1 mod 16, hence p = 1 mod 8,
    hence 2 is a quadratic residue.  VERIFIED at admissible primes:
""")
def leg(a,p): return pow(a,(p-1)//2,p)
print("     p       p mod 16   p mod 8   (2|p)   QR?")
print("     "+"-"*50)
for p in (17,97,113,193,241,257):
    l = leg(2,p); print(f"     {p:<7} {p%16:<10} {p%8:<9} {1 if l==1 else -1:<7} {l==1}")
print("""
    6/6.  SO THE UNIT-PART LAW'S MOD-p FACE RESTS ON QR'S SECOND
    SUPPLEMENT, AND THE ATTRIBUTION IS NOW CITED RATHER THAN IMPLICIT.
    A BANKED ROW ACQUIRING ITS CLASSICAL NAME IS HYGIENE, NOT CONTENT --
    ZERO BITS, AND THE CITE MATTERS.
""")
print("="*74)
