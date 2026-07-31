"""R113 CHECK 1 -- audit DEEP 'THE STRESS TENSOR AND THE CAPACITY LEDGER' sec.2
arithmetic against exact integer binomials.  Exact where feasible (Python
bigints + bit_length), lgamma cross-check for the fractional part."""
import math

n = 2**20; q = 4096; log2p = 256; t = n//2 - q
print(f"n={n} q={q} t={t} n-t={n-t} n-2t={n-2*t} (2q={2*q})")

def l2c_lg(N,k):
    return (math.lgamma(N+1)-math.lgamma(k+1)-math.lgamma(N-k+1))/math.log(2)

# EXACT: big integer, then exact log2 to high precision via bit_length + Fraction
def l2c_exact(N,k):
    C = math.comb(N,k)
    b = C.bit_length()
    # log2 C = (b-1) + log2(C / 2^(b-1)); mantissa computed exactly as a rational
    from fractions import Fraction
    mant = Fraction(C, 1<<(b-1))
    return (b-1) + math.log2(float(mant)), b

print("\n--- (i) ONE CONFIGURATION ---")
e1, b1 = l2c_exact(n,t)
print(f"  EXACT   log2 C(n,t)      = {e1:.4f}   (bit_length {b1})")
print(f"  lgamma  log2 C(n,t)      = {l2c_lg(n,t):.4f}")
print(f"  DEEP claims              ~ 1048522     -> ERROR {1048522-e1:+.2f} bits")
print(f"  R31.2/R39.5 brute lines  = 2^1048519.5 -> DIFF  {1048519.5-e1:+.4f} bits")

print("\n--- (ii) THE BAND ---")
band = q*log2p
print(f"  q*log2p = {band} ; n = {n} ; equal: {band==n}")
print(f"  headroom band - log2C(n,t) = {band-e1:.4f} bits   (DEEP said '~54')")
print(f"  i.e. occupancy 2^{e1-band:.4f}  (R10 banked 2^-56.5)")

print("\n--- (iii) THE PAIR SPACE ---")
e2, b2 = l2c_exact(n-t, t)
print(f"  EXACT   log2 C(n-t,t)    = {e2:.4f}   (bit_length {b2})")
print(f"  DEEP claims              ~ 61055       -> ERROR {61055-e2:+.2f} bits")
tot = e1+e2
print(f"  EXACT   log2[C(n,t)C(n-t,t)] = {tot:.4f}   (DEEP: ~1109577, ERROR {1109577-tot:+.2f})")
print(f"  EXACT   log2 E[N] = tot - n  = {tot-n:.4f}   (DEEP: ~61000, ERROR {61000-(tot-n):+.2f})")

print("\n--- symmetry budget cross-check ---")
phi = n//2
print(f"  n*phi(n) = {n*phi} = 2^{math.log2(n*phi):.4f}  (DEEP: ~39 bits)")

print("\n--- (iv) holographic exponent ---")
print(f"  log_n(q) = {math.log(q)/math.log(n):.6f}  (= 12/20 = 0.6 exactly: {12/20})")
