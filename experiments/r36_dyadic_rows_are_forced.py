"""R36 — is the dyadic-row requirement in R15's chain real?  DECISIVE: yes.

Two independent facts settle it, and both are exact:

  (A) v2(r) is a GALOIS INVARIANT.  sigma_u acts on row indices by r |-> u*r with
      u ODD, so v2(u*r) = v2(r).  The Galois orbits of nonzero row indices are
      EXACTLY the v2-level sets.  The conclusion horb is needed on
      {m : d0(q) does not divide m} = {m : v2(m) <= log2 q}, which is the union
      of the 13 orbits v2 = 0..12.  Galois transports within an orbit and never
      between orbits, so hsize needs a representative of EACH of the 13.

  (B) rowEnergy depends on r ONLY through gcd(r,n) = 2^{v2(r)} — the SAME orbit
      invariant.  So every representative of orbit k costs the same 2^k
      degeneracy.  There is no cheap representative.  The 2048 coprime rows are
      all in orbit 0 and are all exactly as good as row 1 — and no better.

And the mode-12 check: even if (A) were false, the re-basing was worth at most
6.000 bits against a wall of 9.494 bits.  It could not have closed anything.

Every constant below states its quantifier.
"""
from math import log2

# ---- prize parameters -------------------------------------------------------
v1 = 20                      # n = 2^(v+1)
n = 2**v1
k_rs = 2**19
j = 520192
q = n - k_rs - j             # 4096
mbar = k_rs + q              # 528384
phi = n // 2                 # phi(2^20) = 2^19
LOGP = 256.0                 # log2 |F|
def d0(x):
    s = 0
    while 2**s < x + 1: s += 1
    return 2**s
D = d0(q)
Lq = int(log2(q))            # floor(log2 q) = 12

print(f"n = 2^{v1} = {n}   q = {q}   d0 = {D}   phi(n) = {phi}   log2 p = {LOGP:.0f}")
print(f"floor(log2 q) = {Lq};  band meets orbits v2 = 0..{Lq}  ({Lq+1} orbits)")

# ---- (A) the forced factorisation -------------------------------------------
print("\n=== (A) THE DYADIC ROW IS FORCED, row by row ===")
print("Rigidity15.exists_band_odd_factor (:154-164) returns r = 2^k, w with")
print("m = 2^k * w, w ODD, k = v2(m) <= floor(log2 q).  The band row is the 2-PART.")
print("For m = 2^l the only factorisation m = r*u with u odd is u = 1, r = 2^l:")
for l in range(0, Lq + 1):
    m = 2**l
    facs = [(r, m // r) for r in range(1, min(q, m) + 1)
            if m % r == 0 and (m // r) % 2 == 1]
    assert facs == [(m, 1)], (l, facs)
print(f"    verified for l = 0..{Lq}: exactly one factorisation each, r = 2^l.  FORCED.")

# orbits are exactly the v2-level sets
def v2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
small = 2**7                                     # verify the orbit claim at n = 128
orb = {}
for m in range(1, small):
    reps = frozenset(sorted((u * m) % small for u in range(1, small, 2) if (u*m) % small))
    orb.setdefault(v2(m), set()).update(reps)
ok = all(orb[kk] == {m for m in range(1, small) if v2(m) == kk} for kk in orb)
print(f"    orbit = v2-level set, verified exhaustively at n = {small}: {ok}")

# ---- (B) the energy depends only on the orbit invariant ----------------------
print("\n=== (B) rowEnergy DEPENDS ONLY ON THE ORBIT INVARIANT ===")
print("a |-> r*a mod n is gcd(r,n)-to-one, and gcd(r,n) = 2^{v2(r)}.")
print("So the worst-case rowEnergy(r) <= gcd(r,n) * 2t is CONSTANT on each orbit.")
print("=> no representative of orbit k is cheaper than any other.  No escape.")

# ---- the arithmetic, with quantifiers ---------------------------------------
print("\n=== THE ARITHMETIC (mode-12 check) ===")
# REQUIRED: hsize is |sepRes| < p^{q/2}; sepRes is a product over phi(n) conjugates
req = q * LOGP / (2 * phi)
print(f"REQUIRED (all r):  log2 GM  <  q*log2p/(2*phi(n)) = {q}*{LOGP:.0f}/{2*phi}"
      f" = {req:.4f}")
print(f"   [note: q*log2 p = {int(q*LOGP)} = 2^{log2(q*LOGP):.0f} = n, and 2*phi(n) = n —")
print( "    the required exponent is 1 EXACTLY, and it is the Schwarzschild identity again]")

# ACHIEVABLE: Parseval + AM-GM.  |N|^2 <= K^phi with n*rowEnergy <= phi*K, so K = 2E.
# rowEnergy <= 2^k * 2t  =>  K <= 2^{k+2} t  =>  log2 GM <= (1/2)log2(4*2^k*t)
def achievable(t, kk):  return 1.0 + 0.5*log2(t) + kk/2.0

t_worst = min(mbar, n - mbar)          # QUANTIFIER: sup over move sides
t_typ   = 262128                        # QUANTIFIER: the dominant t* (R12.3)
print(f"\nt QUANTIFIERS:  worst-case per-side support t = min(mbar, n-mbar) = {t_worst}")
print(f"                dominant/typical t* = {t_typ}   (R12.3)")
print(f"\n{'orbit k':>8} {'gcd(r,n)':>10} {'#band rows':>11} "
      f"{'achievable@worst':>17} {'deficit':>9} {'achievable@typ':>15}")
tot = 0
for kk in range(0, Lq + 1):
    cnt = sum(1 for r in range(1, q + 1) if v2(r) == kk); tot += cnt
    a_w = achievable(t_worst, kk); a_t = achievable(t_typ, kk)
    print(f"{kk:>8} {2**kk:>10} {cnt:>11} {a_w:>17.4f} {a_w-req:>9.4f} {a_t:>15.4f}")
print(f"{'':>8} {'':>10} {tot:>11}  (= q)")

d_lo = achievable(t_worst, 0) - req
d_hi = achievable(t_worst, Lq) - req
print(f"\nDEFICIT at orbit 0  (all 2048 coprime rows): {d_lo:.4f} bits")
print(f"DEFICIT at orbit 12 (the single row r = {2**Lq}): {d_hi:.4f} bits")
print(f"THE DYADIC TAIL COSTS EXACTLY {d_hi - d_lo:.4f} bits (= floor(log2 q)/2)")
print(f"\nCROSS-CHECKS against banked numbers:")
print(f"  achievable@worst, orbit 0 = {achievable(t_worst,0):.3f}  vs banked 10.494  (R22.1)")
print(f"  achievable@typ,   orbit 0 = {achievable(t_typ,0):.3f}  vs banked 10.000  (R16, typical t*)")
print(f"  required log2 GM = {req:.3f}, i.e. GM < 2 — matches Rigidity15 docstring")

print(f"\n=== VERDICT ===")
print(f"The coprime-only re-basing was worth AT MOST {d_hi-d_lo:.3f} bits.")
print(f"The wall at orbit 0 — where EVERY coprime row already sits — is {d_lo:.3f} bits.")
print(f"Even granted for free, it closes {d_hi-d_lo:.3f} of a {d_hi:.3f}-bit gap and")
print(f"leaves {d_lo:.3f} bits standing.  FAILURE MODE 12 CONFIRMED: the question")
print(f"could not have closed anything.  The dyadic requirement is REAL, and the")
print(f"re-basing is impossible anyway because v2 is a Galois invariant.")

print(f"\n=== THE ONE REAL DELIVERABLE (bookkeeping, not bits) ===")
print(f"hsize/hmult may be restricted from ALL {q} band rows to the {Lq+1} DYADIC")
print(f"rows r = 2^l, l = 0..{Lq}: a strictly weaker hypothesis, hence a strictly")
print(f"stronger theorem, and exists_band_odd_factor ALREADY returns r = 2^k so the")
print(f"proof needs no new mathematics.  Row-count reduction: {q} -> {Lq+1} "
      f"({log2(q/(Lq+1)):.1f} bits of quantifier).")
