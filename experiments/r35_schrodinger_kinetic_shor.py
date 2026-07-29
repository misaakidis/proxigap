"""R35 — Schrödinger / kinetic / phase transitions / Shor-HSP: the arithmetic.

Every number quoted in ROUTES.md R35 and the DEEP.md section, computed here.
Closed form only; lgamma for the large binomials.
"""
from math import lgamma, log, log2, pi

L2 = log(2)
n, k, j = 2**20, 2**19, 520192
q = n - k - j                     # 4096
mbar = k + q                      # 528384
B_ = None
def d0(x):
    s = 0
    while 2**s < x + 1: s += 1
    return 2**s
D = d0(q); B = n // D
LOGP = 256.0

def lc(a, b): return (lgamma(a+1) - lgamma(b+1) - lgamma(a-b+1)) / L2

print(f"n={n}  k={k}  j={j}  q={q}  mbar={mbar}  D={D}  B={B}")

# ---------------------------------------------------------------- HSP / H-perp
# H = m*Z/n with m = n/D, so |H| = D.  H^perp = {r : D | r}, |H^perp| = n/D = B.
print("\n[HSP] H = the block (coset of the order-D subgroup); |H| =", D)
print("      H^perp = {r : D | r},  |H^perp| = n/|H| =", B)
print("      band R = {1..q}, min nonzero elt of H^perp =", D,
      f" -> R cap H^perp = empty  ({q} < {D})")
print("      => the band consists ENTIRELY of characters the HSP measurement")
print("         gives amplitude ZERO to.  Disjoint supports, by construction.")

# --------------------------------------------------- Stone-von Neumann mismatch
dim_weyl = n
log2_dim_config = lc(n, mbar)
print(f"\n[SvN] Weyl/qudit irrep dimension                 = n = {dim_weyl} = 2^{log2(n):.0f}")
print(f"      log2 dim of the configuration space C(n,mbar) = {log2_dim_config:.1f}")
print(f"      i.e. dim(config) = 2^{log2_dim_config:.1f}  vs  dim(Weyl) = {n}")
print(f"      the Weyl dimension is the LOGARITHM of the configuration dimension")
print(f"      (ratio of logs: {log2_dim_config/log2(n):.1f}x)")

# ------------------------------------------------------------- row degeneracies
def v2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
odd_rows = sum(1 for r in range(1, q+1) if r % 2 == 1)
sum_v2   = sum(v2(r) for r in range(1, q+1))
max_v2   = max(v2(r) for r in range(1, q+1))
argmax   = [r for r in range(1, q+1) if v2(r) == max_v2]
print(f"\n[rows] band r = 1..{q};  gcd(r,n) = 2^v2(r) is the COLLISION DEGENERACY")
print(f"       rows with gcd = 1 (odd r): {odd_rows} of {q}  = exactly half")
print(f"       sum of v2(r) over the band: {sum_v2}  (= q - s_2(q) = {q} - 1)")
print(f"       max v2 = {max_v2} at r = {argmax}   -> worst degeneracy 2^{max_v2} = {2**max_v2}")
print(f"       R15's Galois count uses #{{r in R : gcd(r,n)=1}} = q/2 = {q//2}")
print(f"       -> R15's rows are EXACTLY the degeneracy-free ones")

# ------------------------------------------------------------------- fold T*T
print("\n[fold] transfer operator (Tf)(y) = sum_{x^2=y} f(x) on C[mu_n]")
print("       (T*Tf)(x) = f(x) + f(-x)  =>  T*T = I + sigma = 2 P_even")
print(f"       singular values sqrt(2) (mult n/2 = {n//2}) and 0 (mult {n//2})")
print("       NOT unitary -> no Schrodinger evolution; odd functions annihilated")
print(f"       blocks survive: D | n/2 ? {(n//2) % D == 0}  ({n//2}/{D} = {(n//2)//D})")

# ------------------------------------------------------- phase transition table
ceiling = lc(B-1, mbar//D)          # C(127,63)
print(f"\n[table] anchored ceiling log2 C({B-1},{mbar//D}) = {ceiling:.3f}")
print(f"        budget = 128.000 ;  latent heat = {128-ceiling:.3f} bits")
print(f"        m_bar/D = {mbar/D}  -> ceiling parameter floor = {mbar//D}")
print(f"        j/D     = {j/D}  -> two-fluid condensate fraction "
      f"{j//D}/{j/D} = {(j//D)/(j/D):.5f}")
print(f"        (C(127,63) = C(127,64) by symmetry -- the two numbers coincide)")
E_bits = q*LOGP
print(f"        Schwarzschild: E = q*log2 p = {E_bits:.0f} = n = {n} ? {E_bits == n}")

# Page-transition "collision" with d0 -- priced, not banked
lo, hi = 12.5, 13.9
print(f"\n[Page] required replica order in [2^{lo}, 2^{hi}] (3 derivations)")
print(f"       d0 = 2^{log2(D):.0f} lies inside that range.")
print(f"       PRICE: the range is {hi-lo:.1f} bits wide; a randomly placed")
print(f"       integer power of two lands inside with prob ~{(hi-lo):.1f}/1 per bit-decade")
print(f"       -> evidence worth ~{log2(1/(hi-lo)) if (hi-lo)<1 else -log2(hi-lo):.2f} bits.  NOT evidence.  Killed.")

# ------------------------------------------------ row stratification by v2(r)
print("\n[strat] band rows r = 1..q stratified by v2(r) = log2 gcd(r,n):")
print("        row r = 2^k * r' (r' odd) is a mu_{n/2^k} row raised to the 2^k")
print("        (sepRes(twistPoly f 2^k) = |sepRes(n/2^k, f)|^{2^k} -- R16.2's loss)")
tot = 0
for kk in range(0, 13):
    c = sum(1 for r in range(1, q+1) if v2(r) == kk)
    tot += c
    if c: print(f"          v2 = {kk:>2}: {c:>5} rows   degeneracy 2^{kk}")
print(f"          total {tot} = q = {q}")
print(f"        -> the obstruction is a THIN DYADIC TAIL: one row (r={q}) carries")
print(f"           the maximal degeneracy 2^{max_v2}; {odd_rows} rows carry none.")
print("\n[spec] provable one-line generalisation of rowEnergy_one:")
print("        gcd(r,n) = 1  ->  rowEnergy n r A B = 2t")
print("        (a |-> ra is a bijection of Z/n, so rA, rB stay disjoint t-sets)")
