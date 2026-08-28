# R631 -- THE RANK QUESTION, SETTLED FROM THE LEDGER'S OWN FORMULAS.
#
# B126(ii)/B150(iv)/B151(iii):  the TIV arena is Z[zeta_{N*}] with
#       N* = n / 2^{s*-1} = 2A/H,   a* - 1 = 2^{s*-1},   so   N* = n/(a*-1),   rank L = N*/2.
# B135/R519:  a* - 1 = n/log2|F| at the menu row (rho = 1/2, 1/4, 1/8);  a* = 2049 at rho = 1/16
#             (refs/lit/ASSESSMENT.md sec.4).
#
# Evaluated against R630's three criteria:
#   certificate  log2 p > (L/2) log2 L        => TIV-free, unconditionally
#   pigeonhole   log2 p < L                   => a TIV exists, unconditionally
#   heuristic    L < log2 p / log2 3          => expected count 3^L/p < 1   (R528's L* = 161.5)
import math

def arena(n_bits, F_bits, a_star):
    n = 2**n_bits
    Ns = n // (a_star - 1)                 # = 2A/H
    return Ns, Ns//2                       # conductor, rank L = phi(N*) = N*/2

print("== the arena, from the ledger's formulas (n = 2^20, |F| = 2^256) ==")
rows = [("1/2  (menu)", 4097), ("1/4  (menu)", 4097), ("1/8  (menu)", 4097), ("1/16", 2049)]
K = 256
print(f"  {'rate':14s}{'a*':>7s}{'N*':>7s}{'rank L':>9s}{'cert needs':>12s}{'pigeonhole':>12s}"
      f"{'L* = K/log2 3':>15s}{'verdict':>22s}")
for name, a in rows:
    Ns, L = arena(20, K, a)
    cert = L/2*math.log2(L); Lstar = K/math.log2(3)
    verdict = ("heuristically EMPTY, margin %.1f bits" % (K - L*math.log2(3))) if L < Lstar \
              else ("heuristically NON-empty, ~2^%.1f TIVs" % (L*math.log2(3) - K))
    print(f"  {name:14s}{a:>7d}{Ns:>7d}{L:>9d}{cert:>12.1f}{'yes' if K < L else 'no':>12s}"
          f"{Lstar:>15.1f}{verdict:>22s}")

print("\n== scale-invariance at the menu row:  L = (log2|F|)/2, so nothing depends on the field size ==")
print(f"  {'log2|F| = K':>13s}{'rank L=K/2':>12s}{'cert needs':>12s}{'cert bites?':>13s}"
      f"{'pigeonhole?':>13s}{'margin (bits)':>15s}{'density':>9s}")
for K in (31, 64, 128, 256, 512, 1024):
    L = K//2; cert = L/2*math.log2(L)
    print(f"  {K:>13d}{L:>12d}{cert:>12.1f}{('YES' if K > cert else 'no'):>13s}"
          f"{('YES' if K < L else 'no'):>13s}{K - L*math.log2(3):>15.1f}{L*math.log2(3)/K:>9.4f}")
print("  => the certificate bites only for K < 32; the pigeonhole never bites; the margin is always")
print("     K(1 - log2(3)/2) = 0.2075 K bits and the subset-sum density always log2(3)/2 = 0.7925")
print("     (< 0.9408, the CJLOSS low-density threshold) -- B140's 'one BKZ run' is scale-free.")

print("\n== deployed primes AT THE OPERATIVE RANK L = 128 (menu row) ==")
primes = [('BabyBear  2^31-2^27+1', 2**31-2**27+1), ('KoalaBear 2^31-2^24+1', 2**31-2**24+1),
          ('Goldilocks 2^64-2^32+1', 2**64-2**32+1), ('Stark252', 2**251+17*2**192+1),
          ('BN254 (Fr)', 21888242871839275222246405745257275088548364400416034343698204186575808495617),
          ('BLS12-381 (Fr)', 52435875175126190479447740508185965837690552500527637822603658699938581184513)]
L = 128; Ns = 256
for name, p in primes:
    K = math.log2(p); v2 = ((p-1) & -(p-1)).bit_length()-1
    smooth = "yes" if v2 >= Ns.bit_length()-1 else "NO"
    if K < L:   verdict = "TIV EXISTS (pigeonhole)"
    elif K > L/2*math.log2(L): verdict = "proved free"
    else:       verdict = f"open; heuristic margin {K - L*math.log2(3):.1f} bits"
    print(f"  {name:24s} log2 p = {K:6.1f}   v2(p-1) = {v2:2d}  (N*=256 | p-1: {smooth})   {verdict}")
