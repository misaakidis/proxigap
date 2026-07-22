#!/usr/bin/env python3
"""
prize_claim_envelopes.py  — arithmetic for the claim-ready prize envelopes on
in-phase codes (Proximity Prize / ePrint 2026/680 grand LIST + MCA challenges).

New file, this session. No dependence on other experiments; pure arithmetic on
the audited constants of  notes/audit_norm_per_rung_PROMOTED.md §4  and the
dictionary of  notes/dictionary_m_w_delta_rho.md  /  notes/core_object.md.

Coordinates
-----------
  rate            rho = k/n
  agreement       m_agr = (1-delta) n           (challenge m is INTERLEAVING deg)
  excess / syndr. w = m_agr - k = (1-delta-rho) n
  gap to capacity gamma = w/n = (1-rho) - delta          (= capacity - delta)
  Johnson radius  delta_J = 1 - sqrt(rho);   Johnson gap  gamma_J = sqrt(rho)-rho
  RS min distance delta_min = 1 - (k-1)/n = 1 - rho + 1/n

Bound-side list object (norm-per-rung [THM], char-0 max fibre):
  Lambda_0^max(gamma) = C(B, floor(B/2)),  B = n/d0,  d0 = least 2-power > w.
  Base-code list at radius delta (one-sided union over agreement levels):
  |Lambda(C,delta)| <= n * Lambda_0^max          (the audit's  n*C(B,|B/2|) )

Interleaving to C^{=m}:
  crude (Interleaving.lean, [THM Lean]):        |Lambda(C^{=m},delta)| <= |Lambda(C,delta)|^m
  covering (Lemma 2.10 GGR11, [THM ext]):       |Lambda(C^{=m},delta)| <= r*|Lambda(C,delta)|^r,
                                                 r = ceil(log2(delta_min/eta)), eta = delta_min-delta
"""
import math
from math import log2, comb, floor, sqrt, ceil

RATES = [(0.5, 41), (0.25, 42), (0.125, 43), (0.0625, 44)]
# phase thresholds gamma* from audit_norm_per_rung_PROMOTED.md §4 table (exact rung engine)
GAMMA_STAR = {0.5: 0.0820, 0.25: 0.0828, 0.125: 0.0835, 0.0625: 0.0844}
BUDGET_BITS = 128          # eps* = 2^-128
L_WITNESS = 200            # log2 p for the witness prime p ~ 2^199.9
BOX_CEIL = 256             # |F| < 2^256

def H(x):
    if x <= 0 or x >= 1: return 0.0
    return -x*log2(x) - (1-x)*log2(1-x)

def B_of_gamma(gamma, v):
    """B = n/d0, d0 = least power of two strictly exceeding w = gamma*n."""
    n = 2**v
    w = gamma * n
    # least power of two > w
    d0_exp = ceil(log2(w)) if w > 1 else 1
    if 2**d0_exp <= w:
        d0_exp += 1
    d0_exp = min(d0_exp, v)           # d0 <= n
    B = 2**(v - d0_exp)
    return max(B, 1)

def lambda0_bits(gamma, v):
    """log2 of char-0 max fibre C(B, floor(B/2))."""
    B = B_of_gamma(gamma, v)
    return log2(comb(B, B//2)) if B >= 1 else 0.0

def base_list_bits(gamma, v):
    """log2 |Lambda(C,delta)| upper bound = log2( n * C(B,floor(B/2)) )."""
    return v + lambda0_bits(gamma, v)

def r_covering(gamma, rho, v):
    n = 2**v
    delta = (1-rho) - gamma
    delta_min = 1 - rho + 1.0/n
    eta = delta_min - delta          # = gamma + 1/n
    if eta <= 0: return None
    return max(1, ceil(log2(delta_min/eta)))

def interleaved_budget_bits(gamma, rho, v):
    """log2 p needed so r*|Lambda(C,delta)|^r <= 2^-128 p  (Lemma 2.10, m-indep)."""
    r = r_covering(gamma, rho, v)
    bl = base_list_bits(gamma, v)
    return BUDGET_BITS + log2(r) + r*bl, r

def base_budget_bits(gamma, v):
    """log2 p needed so |Lambda(C,delta)| <= 2^-128 p  (base code m=1)."""
    return BUDGET_BITS + base_list_bits(gamma, v)

def gamma_sat(rho, L):
    """attack: max fibre >= average A = C(n,m)/p^w > 2^-128 p  ->  fixed point
       H(rho+gamma) = gamma*L  (n-independent to leading order; -128 negligible)."""
    g = H(rho)/L
    for _ in range(200):
        g = H(rho+g)/L
    return g

def gamma_condensate(rho, v, L):
    """attack via condensate only: C(B,floor(B/2)) > 2^-128 p.  Largest gamma."""
    best = None
    g = 0.0005
    while g < 0.30:
        if lambda0_bits(g, v) > (L - BUDGET_BITS):
            best = g
        g += 0.0002
    return best

def gamma_budget_edge(rho, v, L, mode):
    """largest gamma where the (base|interleaved) budget still fits log2 p = L.
       Returns the SMALLEST gamma that fits (proved-safe pushes to gamma>=this)."""
    g = 0.30
    ok = None
    while g > 0.001:
        if mode == 'base':
            need = base_budget_bits(g, v)
        else:
            need, _ = interleaved_budget_bits(g, rho, v)
        if need <= L:
            ok = g
        g -= 0.0005
    return ok    # smallest gamma at which budget fits

print("="*94)
print("BOUND SIDE (proved-safe) and phase / budget constraints,  witness p ~ 2^200")
print("="*94)
print(f"{'rho':>6} {'v':>3} {'gamma*':>7} {'gJohn':>7} {'B@g*':>5} {'baseListb':>9} "
      f"{'baseNeed':>8} {'m2.10 r':>7} {'intNeed':>8} {'mrgn200(base)':>13}")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    gJ = sqrt(rho) - rho
    B = B_of_gamma(gs, v)
    bl = base_list_bits(gs, v)
    bn = base_budget_bits(gs, v)
    intn, r = interleaved_budget_bits(gs, rho, v)
    print(f"{rho:>6} {v:>3} {gs:>7.4f} {gJ:>7.4f} {B:>5} {bl:>9.2f} "
          f"{bn:>8.1f} {r:>7} {intn:>8.1f} {L_WITNESS-bn:>13.1f}")

print()
print("="*94)
print("INTERLEAVED bound side at p=2^200: effective proved-safe gamma (phase AND int-budget)")
print("="*94)
print(f"{'rho':>6} {'gamma*phase':>11} {'g_intbudget':>11} {'g*_eff':>8} {'delta*_eff':>10} "
      f"{'delta*_base':>11} {'maxCrudeM@200':>13}")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    gb_int = gamma_budget_edge(rho, v, L_WITNESS, 'interleaved')
    gb_base = gamma_budget_edge(rho, v, L_WITNESS, 'base')
    g_eff = max(gs, gb_int if gb_int else 1.0)
    d_eff = (1-rho) - g_eff
    d_base = (1-rho) - max(gs, gb_base if gb_base else 1.0)
    # max crude interleaving factor m with L^m fitting 200 bits at gamma*
    bl = base_list_bits(gs, v)
    max_m = int((L_WITNESS - BUDGET_BITS)//bl)
    print(f"{rho:>6} {gs:>11.4f} {str(round(gb_int,4)) if gb_int else 'none':>11} "
          f"{g_eff:>8.4f} {d_eff:>10.4f} {d_base:>11.4f} {max_m:>13}")

print()
print("="*94)
print("ATTACK SIDE (smallest proved-failing delta),  witness p ~ 2^200")
print("="*94)
print(f"{'rho':>6} {'g_sat(avg)':>10} {'d_sat':>7} {'g_cond':>7} {'d_cond':>7} "
      f"{'g_sat@256':>9}")
for rho, v in RATES:
    gsat = gamma_sat(rho, L_WITNESS)
    dsat = (1-rho) - gsat
    gcond = gamma_condensate(rho, v, L_WITNESS)
    dcond = (1-rho) - gcond if gcond else float('nan')
    gsat256 = gamma_sat(rho, BOX_CEIL)
    print(f"{rho:>6} {gsat:>10.5f} {dsat:>7.4f} {gcond:>7.4f} {dcond:>7.4f} {gsat256:>9.5f}")

print()
print("="*94)
print("THE RESIDUAL  (open interval between proved envelopes), per rate")
print("="*94)
print(f"{'rho':>6} | {'gamma units (open)':>28} | {'delta units (open)':>28}")
print(f"{'':>6} | {'BASE code (m=1)':>28} |")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    gsat = gamma_sat(rho, L_WITNESS)
    d_lo = (1-rho) - gs        # largest proved-safe delta
    d_hi = (1-rho) - gsat      # smallest proved-fail delta
    print(f"{rho:>6} | gamma in ({gsat:.5f}, {gs:.4f}) width {gs-gsat:.4f} "
          f"| delta in ({d_lo:.4f}, {d_hi:.4f}) width {d_hi-d_lo:.4f}")
print(f"{'':>6} | {'INTERLEAVED (Lemma 2.10) @ p=2^200':>28} |")
for rho, v in RATES:
    gb_int = gamma_budget_edge(rho, v, L_WITNESS, 'interleaved')
    g_eff = max(GAMMA_STAR[rho], gb_int if gb_int else 1.0)
    gsat = gamma_sat(rho, L_WITNESS)
    d_lo = (1-rho) - g_eff
    d_hi = (1-rho) - gsat
    print(f"{rho:>6} | gamma in ({gsat:.5f}, {g_eff:.4f}) width {g_eff-gsat:.4f} "
          f"| delta in ({d_lo:.4f}, {d_hi:.4f}) width {d_hi-d_lo:.4f}")

print()
print("field size to certify the INTERLEAVED challenge up to the phase edge gamma* (Lemma 2.10):")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    intn, r = interleaved_budget_bits(gs, rho, v)
    print(f"  rho={rho}: r={r}, need log2 p >= {intn:.1f} bits (witness 2^200 {'OK' if intn<=200 else 'INSUFFICIENT'})")

print()
print("="*94)
print("INTERLEAVED challenge INSIDE THE BOX |F| < 2^256  (Lemma 2.10, r-fold, m-independent)")
print("="*94)
def gamma_int_edge_box(rho, v, ceil_bits, use_n_factor=True):
    """smallest gamma at which the interleaved (Lemma 2.10) budget fits log2 p < ceil."""
    g = 0.30; ok = None
    while g > 0.001:
        r = r_covering(g, rho, v)
        bl = base_list_bits(g, v) if use_n_factor else lambda0_bits(g, v)
        need = BUDGET_BITS + log2(r) + r*bl
        if need <= ceil_bits: ok = g
        g -= 0.0002
    return ok
print(f"{'rho':>6} {'gJohn':>7} {'g*phase':>8} {'g_int@256(n)':>12} {'g_int@256(tight)':>16} "
      f"{'delta*_int(n)':>13} {'delta*_int(tight)':>17}")
for rho, v in RATES:
    gJ = sqrt(rho)-rho; gs = GAMMA_STAR[rho]
    gn  = gamma_int_edge_box(rho, v, 256, True)
    gt  = gamma_int_edge_box(rho, v, 256, False)
    gen = max(gs, gn) if gn else None
    get = max(gs, gt) if gt else None
    dn = (1-rho)-gen if gen else float('nan')
    dt = (1-rho)-get if get else float('nan')
    print(f"{rho:>6} {gJ:>7.4f} {gs:>8.4f} {str(round(gn,4)) if gn else 'none':>12} "
          f"{str(round(gt,4)) if gt else 'none':>16} {dn:>13.4f} {dt:>17.4f}")

print()
print("Interleaved proved-safe RESIDUAL inside the box (n-factor, conservative) vs attack:")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    gn = gamma_int_edge_box(rho, v, 256, True)
    g_eff = max(gs, gn) if gn else None
    gsat = gamma_sat(rho, BOX_CEIL)
    if g_eff:
        print(f"  rho={rho}: interleaved safe gamma>= {g_eff:.4f} (delta<= {(1-rho)-g_eff:.4f}); "
              f"attack gamma< {gsat:.5f} (delta> {(1-rho)-gsat:.4f}); "
              f"residual gamma in ({gsat:.5f},{g_eff:.4f})")
