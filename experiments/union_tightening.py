#!/usr/bin/env python3
"""
union_tightening.py -- the factor-n agreement-level union, tightened, and its
propagation through 680 Lemma 2.10 to the interleaved prize envelope.

Charge item 1 (union/emptiness bookkeeping agent, 2026-07-22).  Extends
experiments/prize_claim_envelopes.py; coordinates with
notes/prize_claim_envelopes_in_phase.md.

THE LOOSENESS.  The base-code one-sided list unions the max fibre over agreement
levels m' >= (1-delta) n:

    |Lambda(C,delta,f)| = sum_{m' >= (1-delta)n} |Lambda^{=m'}|          (DISJOINT: each
                        <= sum_{m'} Lambda_max(m')                        codeword has ONE
                        <= n * C(B, floor(B/2))    <-- current (audit)    agreement w/ f)

    Lambda_max(m') = C(B(w'), floor(B(w')/2)),  w' = m'-k,  B(w') = n/d0(w'),
    d0(w') = least 2-power > w'.

TWO EXACT STRUCTURAL FACTS (both char-0 / rigid-regime [THM], see the note):
 (1) DISJOINT UNION.  Each codeword g in Lambda(C,delta,f) has exactly one
     agreement set M_g = {x: g(x)=f(x)} of one size m_g.  So the union over levels
     is a partition; the sum is exact, no overcount -- but ALSO no double counting
     to exploit: the size n is the *number of levels*, and that is what we cut.
 (2) DYADIC DECAY.  B(w') = n/d0(w') is constant across a dyadic block
     w' in [d0/2, d0) and HALVES at each block boundary, so
     Lambda_max = C(B, .) ~ 2^B / sqrt(B) drops by a SQUARE ROOT each block.
     Hence sum_{m'} Lambda_max(m') is dominated by the first block:
        <= (width of first block) * Lambda_max(m_0) * (1 + geometric tail)
     first-block width = d0(w_0) - w_0 <= d0/2 <= w_0 = gamma*n.
     => the factor n collapses to O(d0) = O(gamma n) = O(n/B).

This file computes the EXACT tightened union sum (summing the real C(B(w'),.) over
all levels) and four union models, then recomputes the base and Lemma-2.10
interleaved field-size budgets and reports restored delta*/margins per rate.

Union models:
  'n'    : n * C(B,B/2)              current audit (conservative)
  'exact': sum_{w'=w0..n-k} C(B(w'),.)   the honest tightened union  [THM, this note]
  'd0'   : (d0/2) * C(B,B/2)         O(d0) closed form               [THM]
  'B'    : B * C(B,B/2)              aspirational (needs level-emptiness -- NOT proved)
  '1'    : C(B,B/2)                  condensate-only (single max fibre; note's 'tight')
"""
import math
from math import log2, comb, sqrt, ceil

RATES = [(0.5, 41), (0.25, 42), (0.125, 43), (0.0625, 44)]
GAMMA_STAR = {0.5: 0.0820, 0.25: 0.0828, 0.125: 0.0835, 0.0625: 0.0844}
BUDGET_BITS = 128
L_WITNESS = 200
BOX_CEIL = 256


def d0_of_w(w):
    """least power of two strictly greater than w (w>=1)."""
    e = max(1, ceil(log2(w + 1e-9)))
    if 2 ** e <= w:
        e += 1
    return 2 ** e


def B_of(w, v):
    d0 = min(d0_of_w(w), 2 ** v)
    return max(2 ** v // d0, 1)


def lam_bits(w, v):
    B = B_of(w, v)
    return log2(comb(B, B // 2)) if B >= 2 else 0.0


def exact_union_bits(gamma, v, rho):
    """log2 of sum_{m'=m0}^{n} Lambda_max(m'), summed in log-space over dyadic blocks.
    m0 = smallest agreement level (largest delta); w' = m'-k runs w0 .. n-k."""
    n = 2 ** v
    k = int(round(rho * n))
    w0 = max(1, int(round(gamma * n)))
    # iterate over dyadic blocks of w'; within a block B is constant.
    total_log = None
    w = w0
    wmax = n - k
    while w <= wmax:
        d0 = min(d0_of_w(w), n)
        block_hi = min(d0 - 1, wmax)          # last w' with this d0
        levels = block_hi - w + 1
        B = max(n // d0, 1)
        lb = log2(comb(B, B // 2)) if B >= 2 else 0.0
        term = log2(levels) + lb              # log2(levels * C(B,.))
        # log-sum-exp accumulate
        if total_log is None:
            total_log = term
        else:
            hi = max(total_log, term); lo = min(total_log, term)
            total_log = hi + log2(1 + 2 ** (lo - hi))
        w = block_hi + 1
    return total_log


def base_list_bits(gamma, v, rho, model):
    w0 = max(1, int(round(gamma * (2 ** v))))
    lam = lam_bits(w0, v)
    d0 = min(d0_of_w(w0), 2 ** v)
    B = B_of(w0, v)
    if model == 'n':
        return v + lam
    if model == 'exact':
        return exact_union_bits(gamma, v, rho)
    if model == 'd0':
        return log2(max(1, d0 // 2)) + lam
    if model == 'B':
        return log2(B) + lam
    if model == '1':
        return lam
    raise ValueError(model)


def r_covering(gamma, rho, v):
    n = 2 ** v
    delta = (1 - rho) - gamma
    delta_min = 1 - rho + 1.0 / n
    eta = delta_min - delta
    if eta <= 0:
        return None
    return max(1, ceil(log2(delta_min / eta)))


def base_budget(gamma, v, rho, model):
    return BUDGET_BITS + base_list_bits(gamma, v, rho, model)


def int_budget(gamma, v, rho, model):
    r = r_covering(gamma, rho, v)
    bl = base_list_bits(gamma, v, rho, model)
    return BUDGET_BITS + log2(r) + r * bl, r


def H(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def gamma_sat(rho, L):
    g = H(rho) / L
    for _ in range(300):
        g = H(rho + g) / L
    return g


print("=" * 100)
print("ITEM 1: THE TIGHTENED AGREEMENT-LEVEL UNION  (witness p ~ 2^200, eps*=2^-128)")
print("=" * 100)
print(f"{'rho':>6} {'gamma*':>7} {'B':>4} {'d0/2 bits':>9} "
      f"{'base_n':>7} {'base_exact':>10} {'base_d0':>8} {'base_B':>7} {'base_1':>7}")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    w0 = int(round(gs * 2 ** v))
    B = B_of(w0, v)
    d0 = min(d0_of_w(w0), 2 ** v)
    row = [base_list_bits(gs, v, rho, mdl) for mdl in ('n', 'exact', 'd0', 'B', '1')]
    print(f"{rho:>6} {gs:>7.4f} {B:>4} {log2(d0//2):>9.2f} "
          f"{row[0]:>7.2f} {row[1]:>10.2f} {row[2]:>8.2f} {row[3]:>7.2f} {row[4]:>7.2f}")

print()
print("=" * 100)
print("INTERLEAVED (Lemma 2.10) FIELD-SIZE BUDGET at the phase edge gamma*, per union model")
print("bits needed; box ceiling 256; witness 200.  r = covering exponent.")
print("=" * 100)
print(f"{'rho':>6} {'r':>3} {'int_n':>7} {'int_exact':>9} {'int_d0':>7} {'int_B':>7} {'int_1':>7} "
      f"{'<=256?exact/B/1':>16}")
for rho, v in RATES:
    gs = GAMMA_STAR[rho]
    vals = {}
    for mdl in ('n', 'exact', 'd0', 'B', '1'):
        b, r = int_budget(gs, v, rho, mdl)
        vals[mdl] = b
    fit = f"{vals['exact']<=256}/{vals['B']<=256}/{vals['1']<=256}"
    print(f"{rho:>6} {r:>3} {vals['n']:>7.1f} {vals['exact']:>9.1f} {vals['d0']:>7.1f} "
          f"{vals['B']:>7.1f} {vals['1']:>7.1f} {fit:>16}")

print()
print("=" * 100)
print("RESTORED INTERLEAVED delta* INSIDE THE BOX |F|<2^256, per union model")
print("(smallest gamma whose r-fold Lemma-2.10 budget fits 256 bits; delta* = 1-rho-gamma,")
print(" floored at the phase edge gamma*)")
print("=" * 100)


def gamma_int_box(rho, v, model, ceil_bits=256):
    g = 0.30
    ok = None
    gs = GAMMA_STAR[rho]
    while g > 0.001:
        b, r = int_budget(g, v, rho, model)
        if b <= ceil_bits:
            ok = g
        g -= 0.0002
    return max(ok, gs) if ok else None


print(f"{'rho':>6} {'gJohn':>7} {'g* phase':>8} | "
      f"{'g_box(n)':>8} {'d*(n)':>7} | {'g_box(exact)':>12} {'d*(exact)':>9} | "
      f"{'g_box(B)':>8} {'d*(B)':>7}")
for rho, v in RATES:
    gJ = sqrt(rho) - rho
    gs = GAMMA_STAR[rho]
    out = []
    for mdl in ('n', 'exact', 'B'):
        gb = gamma_int_box(rho, v, mdl)
        d = (1 - rho) - gb if gb else float('nan')
        out.append((gb, d))
    print(f"{rho:>6} {gJ:>7.4f} {gs:>8.4f} | "
          f"{(round(out[0][0],4) if out[0][0] else 'none'):>8} {out[0][1]:>7.4f} | "
          f"{(round(out[1][0],4) if out[1][0] else 'none'):>12} {out[1][1]:>9.4f} | "
          f"{(round(out[2][0],4) if out[2][0] else 'none'):>8} {out[2][1]:>7.4f}")

print()
print("=" * 100)
print("BASE-CODE (m_int=1) envelope at witness p=2^200, restored per model")
print("=" * 100)
print(f"{'rho':>6} {'dJohn':>7} {'d*_base(n)':>10} {'d*_base(exact)':>14} {'margin_exact_to256':>18}")
for rho, v in RATES:
    gJ = sqrt(rho) - rho
    dJ = 1 - sqrt(rho)
    gs = GAMMA_STAR[rho]
    # base code always fits 200 at phase edge for every model (<=48 bits); delta* = 1-rho-gamma*
    d_base = (1 - rho) - gs
    need_exact = base_budget(gs, v, rho, 'exact')
    print(f"{rho:>6} {dJ:>7.4f} {d_base:>10.4f} {d_base:>14.4f} {BOX_CEIL-need_exact:>18.1f}")

print()
print("attack boundary (unchanged): gamma_sat / delta_LDC per rate at p=2^200 and box 2^256")
for rho, v in RATES:
    gsat = gamma_sat(rho, L_WITNESS)
    print(f"  rho={rho}: gamma_sat={gsat:.5f} delta_LDC={(1-rho)-gsat:.4f} "
          f"(box: gamma_sat={gamma_sat(rho,256):.5f})")
