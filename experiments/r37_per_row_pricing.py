"""R37 — price the per-row-multiplicity repair BEFORE tracing (the R36 diagnostic).

The candidate: replace orbit_rigid_of_mult_of_norm_lt''s uniform p^{q/2} by a
per-row p^{M_l}, letting #71's dyadic_energy_audit close row-by-row with per-row
K_l instead of one uniform K.

THE PRICE, computed first (one line):
    the repair's job is to relax the BUDGET at rows where the COST is high.
    Multiplicity15's own docstring says the naive per-row count M_l ~ q/2^{l+1}
    is an UNDERCOUNT by exactly 2^l (each v2 = l row occurs 2^l times among the
    2^v factors), and that the uniform q/2 "is still right".
    So the per-row budget is at BEST equal to the uniform one.
    MAXIMUM VALUE OF THE REPAIR: 0 bits.
    *** THAT PRE-TRACE PRICE IS WRONG, AND THE SCRIPT SHOWS WHY. ***  It was read
    off the docstring's PROSE instead of off the formula 2^l*ceil(q/2^{l+1}); the
    CEILING at the top dyadic level makes M(Lq) = q, twice the uniform bound.
    Actual value of the repair: +0.5000 bits, with the binding row moving 12 -> 11.

CONVENTIONS (both stated, because the factor 2 between them is easy to lose):
    K-units   : hfire is K^phi(n) < p^{2*(q/2)}, i.e. log2 K < q*log2p/phi(n)
    root-units: log2 GM = (1/2) log2 K          (|rowNorm|^2 <= K^phi)
Self-validates against the banked 9.4943 / 15.4943 / 10.494 / 10.000.
"""
from math import log2, ceil

v1 = 20
n = 2**v1
k_rs = 2**19
j = 520192
q = n - k_rs - j                 # 4096
mbar = k_rs + q                  # 528384
phi = n // 2                     # totient(2^20)
LOGP = 256.0
Lq = int(log2(q))                # 12
t_worst = min(mbar, n - mbar)    # QUANTIFIER: sup over move sides = 520192
t_typ = 262128                   # QUANTIFIER: dominant t* (R12.3)

print(f"n=2^{v1} q={q} phi={phi} log2p={LOGP:.0f} Lq={Lq}")
print(f"t QUANTIFIERS: worst-case per-side {t_worst}, typical t* {t_typ}\n")

# ---------- the budget, both conventions ------------------------------------
budget_K = q * LOGP / phi                    # log2 K allowed, uniform M = q/2
print("=== BUDGET (uniform multiplicity M = q/2, the current hypothesis) ===")
print(f"  hfire: K^phi < p^(2*(q/2)) = p^q  =>  log2 K < q*log2p/phi "
      f"= {q}*{LOGP:.0f}/{phi} = {budget_K:.4f}   (K-units)")
print(f"                                        log2 GM < {budget_K/2:.4f}   (root-units)")

# ---------- the cost ---------------------------------------------------------
# n*E <= phi*K  =>  K >= n*E/phi = 2E ;  E(f,2^l) <= gcd*2t = 2^l * 2t
def cost_K(t, l):   return l + 2.0 + log2(t)          # log2 K needed at row 2^l
def cost_GM(t, l):  return cost_K(t, l) / 2.0

# ---------- the two multiplicity counts, exactly -----------------------------
def M_naive(l):
    """#{i >= 0 : 2^l (2i+1) <= q} -- the rows Multiplicity15 uses DIRECTLY."""
    return sum(1 for i in range(0, q) if 2**l * (2*i + 1) <= q)

def M_true(l):
    """naive count times the wrap-around 2^l (Multiplicity15 docstring, para 3).

    EXACTLY: M(l) = 2^l * #{odd u : 2^l u <= q} = 2^l * ceil(q / 2^{l+1}).
    The CEILING is the whole story -- it is >= q/2 always, with equality iff
    2^{l+1} | q, and it is STRICT at the top dyadic level l = floor(log2 q)."""
    return 2**l * M_naive(l)

print("\n=== THE TWO MULTIPLICITY COUNTS (Multiplicity15.lean docstring, verbatim) ===")
print('  "the band rows this argument can use DIRECTLY are the odd multiples')
print('   2^k(2i+1) <= q, of which there are ~ q/2^{k+1}"          -> M_naive')
print('  "the missing factor 2^k is exactly its 2^s units each ... each row with')
print('   v2 = k occurs 2^k times among the 2^v factors"           -> M_true = 2^k M_naive')
print(f"\n{'l':>3} {'M_naive':>8} {'q/2^(l+1)':>10} {'M_true':>8} "
      f"{'budget_K(naive)':>16} {'budget_K(true)':>15}")
for l in range(0, Lq + 1):
    mn, mt = M_naive(l), M_true(l)
    print(f"{l:>3} {mn:>8} {q/2**(l+1):>10.4g} {mt:>8} "
          f"{2*mn*LOGP/phi:>16.6f} {2*mt*LOGP/phi:>15.4f}")
assert all(M_true(l) == 2**l * -(-q // 2**(l+1)) for l in range(0, Lq + 1))
flat = [l for l in range(0, Lq+1) if M_true(l) == q//2]
big  = [l for l in range(0, Lq+1) if M_true(l) >  q//2]
print(f"\n  M_true(l) = 2^l * ceil(q/2^(l+1)) -- verified against the closed form.")
print(f"  = q/2 = {q//2} for l in {flat[0]}..{flat[-1]};  STRICTLY LARGER for l in {big}")
print(f"  M_true({Lq}) = {M_true(Lq)} = q = TWICE the uniform bound.  The CEILING does it:")
print(f"  at the top dyadic level ceil(q/2^(Lq+1)) = ceil(0.5) = 1, not 0.5.")
print(f"\n  SIGN QUESTION, ANSWERED -- AND THE PREMISE IS BACKWARDS:")
print(f"    M_naive({Lq}) = {M_naive(Lq)}, NOT 0 (the row itself always qualifies), and")
print(f"    M_true({Lq}) = {M_true(Lq)} is the LARGEST multiplicity of any dyadic row.")
print(f"    The budget does not vanish at the top row -- it DOUBLES there.")

# ---------- the three pricings ----------------------------------------------
print("\n=== PRICING (root-units; deficit = cost - budget) ===")
print(f"{'l':>3} {'cost_GM@worst':>14} {'A: uniform q/2':>15} {'B: per-row M_l':>15} {'B-A':>8}")
defA, defB = [], []
for l in range(0, Lq + 1):
    c = cost_GM(t_worst, l)
    bA = budget_K / 2                       # uniform M = q/2  -> 1.0000
    bB = M_true(l) * LOGP / phi             # per-row CORRECT count
    defA.append(c - bA); defB.append(c - bB)
    print(f"{l:>3} {c:>14.4f} {c-bA:>13.4f} {c-bB:>13.4f} {(c-bB)-(c-bA):>8.4f}")

print(f"\n  A (uniform M, per-row or uniform K): binding row l={defA.index(max(defA))}, "
      f"deficit {max(defA):.4f} bits")
print(f"  B (per-row M_l = 2^l ceil(q/2^(l+1))): binding row l={defB.index(max(defB))}, "
      f"deficit {max(defB):.4f} bits")
print(f"\n  THE REPAIR BUYS {max(defA)-max(defB):+.4f} BITS, and MOVES THE BINDING ROW")
print(f"  FROM l={defA.index(max(defA))} TO l={defB.index(max(defB))}.")
print(f"  My pre-trace price said 'at most 0 bits'.  THAT PRICE WAS WRONG: it was read")
print(f"  off the docstring's PROSE ('the uniform q/2 is still right') instead of off")
print(f"  the FORMULA 2^l*ceil(q/2^(l+1)).  The ceiling at the top level is the gain.")

# per-row K vs uniform K, under the correct uniform M
print("\n=== DOES PER-ROW K ALONE BUY ANYTHING? ===")
print("  uniform K must satisfy K >= 2*max_l E_l, so every row is priced at the worst;")
print("  per-row K_l prices each row separately and the audit is a conjunction over l,")
print("  so it fires iff EVERY row fires iff the WORST row fires.  max = max.")
print(f"  uniform-K binding deficit  = {max(defA):.4f} bits (l = {defA.index(max(defA))})")
print(f"  per-row-K binding deficit  = {max(defA):.4f} bits (same row, same number)")
print("  => PER-ROW K BUYS EXACTLY 0 BITS.  A conjunction is governed by its worst term.")

# ---------- cross-validation against the corpus ------------------------------
print("\n=== CROSS-VALIDATION (against banked numbers, not against itself) ===")
checks = [("orbit 0, worst t   (R36 / R22.1 10.494)", cost_GM(t_worst, 0),  10.4943),
          ("orbit 0 deficit    (R36 9.4943)",          cost_GM(t_worst, 0) - 1.0, 9.4943),
          ("orbit 12 deficit   (R36 15.4943)",         cost_GM(t_worst, 12) - 1.0, 15.4943),
          ("orbit 0, typical t (R16 10.000)",          cost_GM(t_typ, 0),   10.0000)]
for name, got, want in checks:
    print(f"  {name:<42} computed {got:9.4f}  banked {want:9.4f}  "
          f"{'OK' if abs(got-want) < 5e-4 else 'MISMATCH'}")
    assert abs(got - want) < 5e-4

# ---------- the one-number restatement ---------------------------------------
print("\n=== THE ONE-NUMBER RESTATEMENT (what IS free) ===")
Kmax = 2.0 ** budget_K
print(f"  hfire needs log2 K < {budget_K:.4f}, i.e. K < {Kmax:.4f}; and K >= 2*max_l E_l,")
print(f"  so the ENTIRE 13-number audit is the single inequality")
print(f"        max_(l <= {Lq}) rowEnergy(f, 2^l)  <  {Kmax/2:.4f}")
print(f"  The 13 numbers enter hfire ONLY through their maximum -- hfire quantifies one K.")
print(f"  A priori that max is attained at l = {Lq} (bound 2^l*2t increases in l) -- but")
print(f"  the BINDING row for the CRITERION is l = 11, because row 12's budget doubles.")
Emin = 2 * (q + 1)
print(f"  REALITY CHECK: any nonzero move has rowEnergy >= 2t >= 2(q+1) = {Emin},")
print(f"  against the required < {Kmax/2:.4f}.  The audit is not merely undischarged;")
print(f"  at the prize it is FALSE, by {log2(Emin/(Kmax/2)):.4f} bits in K-units")
print(f"  ( = {log2(Emin/(Kmax/2))/2:.4f} in root-units, the l=0 deficit at t = q+1).")

# ---------- the ABSOLUTE ceiling of the repair, and a q-sweep ----------------
print("\n=== THE REPAIR'S ABSOLUTE CEILING: 1.0000 BIT, AT ANY q ===")
print("  M(l)/(q/2) = 2^(l+1) ceil(q/2^(l+1)) / q = ceil(x)/x with x = q/2^(l+1).")
print("  l <= floor(log2 q) forces x >= 1/2, and ceil(x)/x <= 2 on [1/2, inf),")
print("  with equality exactly at x = 1/2.  So the budget gains AT MOST 1 bit,")
print("  attained iff q is an exact power of two at the top dyadic level.")
def prof(qq):
    LL = int(log2(qq))
    return [2**l * -(-qq // 2**(l+1)) for l in range(LL + 1)]
print(f"\n  q-sweep (gain at the binding row, and where the binding row moves):")
for qq in (4096, 4097, 4095, 4088, 3000, 1024, 1000, 256, 255):
    LL = int(log2(qq)); P = prof(qq)
    dA = [l/2 for l in range(LL+1)]
    dB = [l/2 - log2(P[l]/(qq/2)) for l in range(LL+1)]
    print(f"    q={qq:>5}  gain {max(dA)-max(dB):+.4f} bits   binding l: "
          f"{dA.index(max(dA))} -> {dB.index(max(dB))}")
assert abs((max([l/2 for l in range(Lq+1)])
            - max([l/2 - log2(prof(q)[l]/(q/2)) for l in range(Lq+1)])) - 0.5) < 1e-12
print(f"\n  AT THE PRIZE: +0.5000 bits against a wall of 14.9943.  Mode 12 stands,")
print(f"  with the CORRECTED numbers: wall 14.9943 at l=11, not 15.4943 at l=12.")
