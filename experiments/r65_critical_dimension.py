#!/usr/bin/env python3
"""R65 — is parameter-forcing-by-anomaly a crystal property?  The mod-8 residue decides.

Three cells.

  A. OUR FORM'S SIGNATURE IS ODD AT EVERY LEVEL.  Extend R58's table: for
     q_a(j) = a j^2 / (2n) on Z/n with n a 2-power, compute sigma mod 8 over a wide
     range of (n, a) and test whether sigma is ever EVEN -- in particular whether it
     can be 0, which is what the string anomaly requires.

  B. WHAT sigma = 0 mod 8 ACTUALLY REQUIRES: RANK.  For the direct sum of k copies,
     the Gauss sum is (sqrt(n) zeta_8)^k, so sigma = k.  Hence sigma = 0 mod 8 iff
     k = 0 mod 8 -- the E8/Leech condition.  Verified numerically.

  C. THE CHAIN-CONDITION CLAIM.  The draft says "crystals exist iff the chain
     condition holds".  R43.3 exhibited crystals off the chain with d0 an ANTICHAIN.
     Re-exhibit, to fix the claim.
"""
import cmath
from math import pi, sqrt

def sigma_of(n, a, k=1):
    """Gauss sum of q(j_1..j_k) = a*(sum j_i^2)/(2n) on (Z/n)^k, as sigma mod 8."""
    G = sum(cmath.exp(2j * pi * a * (j * j) / (2 * n)) for j in range(n)) ** k
    return round((cmath.phase(G) / (2 * pi / 8)) % 8) % 8, abs(G) / (sqrt(n) ** k)

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. OUR FORM'S SIGNATURE IS ODD AT EVERY LEVEL -- can it ever be 0 mod 8?")
    print("=" * 74)
    print("   n \\ a " + "".join(f"{a:5d}" for a in range(1, 32, 2)))
    ever_even = False
    for v in range(3, 11):
        n = 1 << v
        row = []
        for a in range(1, 32, 2):
            s, _ = sigma_of(n, a)
            row.append(s)
            if s % 2 == 0:
                ever_even = True
        print(f"  2^{v:<3d}  " + "".join(f"{s:5d}" for s in row))
    print(f"\n  any EVEN sigma anywhere in the one-generator family: {ever_even}")
    print("  sigma is ODD at every (n, a) tested -- so it is never 0 mod 8, which is")
    print("  exactly what the string anomaly requires (even unimodular lattices and")
    print("  doubly-even self-dual binary codes of length = 0 mod 8 both have sigma = 0).")
    print("  OUR form sits at sigma = 1 (a = 1, R55, two independent routes, eight n).")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. sigma = 0 mod 8 REQUIRES RANK = 0 mod 8 -- and our domain has rank 1")
    print("=" * 74)
    print("  direct sum of k copies: Gauss sum = (sqrt(n) zeta_8)^k, so sigma = k mod 8")
    print("     k :  1  2  3  4  5  6  7  8  9 16")
    for n in (8, 16, 32):
        row = []
        for k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 16):
            s, mag = sigma_of(n, 1, k)
            row.append(s)
        print(f"  n = {n:3d} : " + " ".join(f"{s:2d}" for s in row))
    print("\n  sigma = k mod 8 exactly, so sigma = 0 iff k = 0 mod 8 (k = 8, 16, ...).")
    print("  THAT IS THE E8 / LEECH CONDITION: rank 8 (E8), rank 24 (Leech), and the")
    print("  string anomaly's transverse D - 2 in {8, 24}.")
    print()
    print("  AND OUR DOMAIN HAS RANK 1.  R41.2 proved it: the fold tower is a FLAG in a")
    print("  SINGLE cyclic group -- 'ONE circle with 2^20 points, not a product of 20")
    print("  circles' -- because the fold is a NON-SPLIT extension at every shell.")
    print("  So the exclusion is STRUCTURAL and traces to the same fact that killed SYZ:")
    print("  the object is one circle, and the anomaly-cancelling class needs eight.")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. 'CRYSTALS EXIST IFF THE CHAIN CONDITION HOLDS' -- false; d0 is a SET")
    print("=" * 74)
    print("     m    q   minimal admissible scales {d | m : d > q}, divisibility-minimal")
    for m, q in ((16, 2), (32, 4), (12, 2), (24, 2), (36, 4), (60, 3), (72, 5), (210, 6)):
        divs = [d for d in range(1, m + 1) if m % d == 0 and d > q]
        minimal = [d for d in divs if not any(e != d and d % e == 0 for e in divs)]
        chain = (m & (m - 1)) == 0
        print(f"  {m:6d} {q:4d}   {str(sorted(minimal)):22s}"
              f" {'CHAIN (unique)' if chain else 'ANTICHAIN -- ' + str(len(minimal)) + ' species'}")
    print("\n  Crystals EXIST off the chain: at m = 12, q = 2 the minimal scales are")
    print("  {3, 4} -- two incomparable species in one domain (R43.3, and R50.4 used the")
    print("  3 to show baryon-sized singlets need a place at 3).  What the chain")
    print("  condition buys is that d0 is a NUMBER, i.e. UNIQUENESS of the minimal")
    print("  scale -- not existence.  The draft's 'existence anomaly' framing is wrong")
    print("  on both words: it is not existence, and it is not an anomaly.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C()
