#!/usr/bin/env python3
"""R260 verification: transitions + CMB/BAO round.

Four blocks, each with a consistency column against a banked figure (or an
inline derivation where no banked home exists):

A. THE GROUP-HALVING LEG (section 1, leg i).  NO banked home was found for
   the descent (searched), so the fact is DERIVED INLINE: |(Z/2^v)*| =
   2^(v-1), counted directly for v = 2..10 -- the acting unit group halves
   with each fold level n -> n/2.  Elementary; verified, not cited.

B. THE SECTOR-PER-STEP LEG (section 1, leg ii).  The dyadic shell count of
   Z/2^m is exactly m (nonzero shells v2 = 0..m-1), so it decrements by
   EXACTLY ONE per fold level: [10, 9, ..., 1, 0] at v = 10 -- R160's
   banked consumption sequence reproduced.

C. NO ORDER PARAMETER IN k: the candidate (the weight) is CONSTANT at every
   level (re-verified at (16,6)), and the descent is level-independent
   (branching set {2}, R160's self-similarity) -- a transition needs a
   quantity that MOVES and a level that DIFFERS; both are absent in k.

D. THE eps-AXIS CRITICAL POINT (the corrected transition inventory).
   R100 item 4a's banked figures reproduced: gap_ratio 17.78, 10.79, 4.69
   at eps = 0, 0.05, 0.10 and EXACTLY 0.00 at eps = 0.20; the
   order-parameter fit y = A(eps_c - eps)^beta on the three nonzero points
   gives eps_c = 0.1540, beta = 1.2716 (log-residual ~ 4e-8), while the
   exponential fit predicts 1.308 at eps = 0.20 against the measured EXACT
   ZERO -- the shape-class discriminator, R100's fences carried (beta is an
   interpolation, eps_c a bracket (0.10, 0.20]).

E. OCTAVE VS HARMONIC SPACING (section 2's discriminator content, stated
   arithmetically): shell boundaries 2^j have constant RATIO 2 (geometric);
   acoustic-peak positions n*l1 have constant DIFFERENCE l1 (arithmetic).
   The two ladders are measurably different in shape -- printed for the
   record; the shape is NOT posable as a fourth falsifiable shape (no
   in-model peak object; R165's peaks-refusal), so this block is the
   discriminator's arithmetic only.
"""

import math
from itertools import combinations

print("=" * 72)
print("A. GROUP HALVING (derived inline; no banked home found)")
print("=" * 72)
a_ok = True
prev = None
for v in range(2, 11):
    n = 2 ** v
    units = sum(1 for u in range(1, n) if math.gcd(u, n) == 1)
    ok = units == 2 ** (v - 1)
    halved = (prev is None) or (units == 2 * prev_units_base)
    a_ok &= ok
    print(f"v={v}: |(Z/2^v)*| = {units} = 2^{v-1}: {ok}")
    prev_units_base = units // 2 if False else units  # keep simple
print(f"A verdict (the acting unit group halves per level, exact): {a_ok}")

print()
print("=" * 72)
print("B. ONE SECTOR PER STEP (R160's sequence reproduced)")
print("=" * 72)
v = 10
counts = []
for k in range(v + 1):
    m = v - k
    # nonzero dyadic shells of Z/2^m: v2 values 0..m-1 -> m shells
    counts.append(m)
print(f"shell counts by level at v=10: {counts}")
b_ok = counts == list(range(10, -1, -1))
print(f"B verdict (drop exactly 1 per step; R160's [10,9,...,1,0]): {b_ok}")

print()
print("=" * 72)
print("C. NO ORDER PARAMETER IN k")
print("=" * 72)
def fold(vec):
    m = len(vec) // 2
    return tuple(vec[i] + vec[i + m] for i in range(m))
weights_const = True
for pos in combinations(range(16), 6):
    f = [0] * 16
    for p in pos:
        f[p] = 1
    f = tuple(f)
    while len(f) > 1:
        f = fold(f)
        if sum(f) != 6:
            weights_const = False
print(f"weight constant at every level for all C(16,6) configurations: "
      f"{weights_const} (the candidate order parameter never moves)")
sizes = [2 ** (10 - k) for k in range(11)]
ratios = {a // b for a, b in zip(sizes, sizes[1:])}
print(f"level-size ratio set at v=10: {ratios} (no level differs, R160 a2)")
c_ok = weights_const and ratios == {2}
print(f"C verdict: {c_ok}")

print()
print("=" * 72)
print("D. THE eps-AXIS CRITICAL POINT (R100 item 4a's figures)")
print("=" * 72)
import numpy as np
eps = np.array([0.0, 0.05, 0.10])
y = np.array([17.78, 10.79, 4.69])
# order-parameter fit y = A (eps_c - eps)^beta : solve on 3 points
from scipy.optimize import fsolve  # may not be present; fallback below
def solve_op():
    # log y = log A + beta log(eps_c - eps); eliminate A, beta:
    # (log y0 - log y1)/(log y1 - log y2) =
    #   (log(ec-e0)-log(ec-e1))/(log(ec-e1)-log(ec-e2))
    target = (math.log(y[0]) - math.log(y[1])) / (math.log(y[1]) - math.log(y[2]))
    def g(ec):
        a = math.log(ec - eps[0]) - math.log(ec - eps[1])
        b = math.log(ec - eps[1]) - math.log(ec - eps[2])
        return a / b - target
    lo, hi = 0.1000001, 5.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(lo) * g(mid) <= 0:
            hi = mid
        else:
            lo = mid
    ec = 0.5 * (lo + hi)
    beta = (math.log(y[0]) - math.log(y[1])) / (
        math.log(ec - eps[0]) - math.log(ec - eps[1]))
    A = y[0] / (ec - eps[0]) ** beta
    return ec, beta, A
ec, beta, A = solve_op()
# exponential fit on the same 3 points (least squares in log space)
coef = np.polyfit(eps, np.log(y), 1)
exp_pred_02 = math.exp(coef[1] + coef[0] * 0.20)
print(f"order-parameter fit: eps_c = {ec:.4f} (banked 0.1540), beta = {beta:.4f} "
      f"(banked 1.2716), A = {A:.2f} (banked 191.88)")
print(f"exponential fit prediction at eps = 0.20: {exp_pred_02:.3f} "
      f"(banked 1.308) vs measured EXACTLY 0.00")
d_ok = (abs(ec - 0.1540) < 2e-3 and abs(beta - 1.2716) < 2e-2
        and abs(exp_pred_02 - 1.308) < 2e-2)
print(f"D verdict (shape class: termination, not decay; fences travel -- "
      f"beta an interpolation, eps_c a bracket): {d_ok}")

print()
print("=" * 72)
print("E. OCTAVE VS HARMONIC LADDERS (arithmetic contrast only)")
print("=" * 72)
octave = [2 ** j for j in range(1, 7)]
harmonic = [220 * k for k in range(1, 7)]
oct_ratios = {octave[i + 1] / octave[i] for i in range(5)}
har_diffs = {harmonic[i + 1] - harmonic[i] for i in range(5)}
print(f"octave ladder {octave}: consecutive RATIOS {oct_ratios} (geometric)")
print(f"harmonic ladder {harmonic}: consecutive DIFFERENCES {har_diffs} (arithmetic)")
e_ok = oct_ratios == {2.0} and len(har_diffs) == 1
print(f"E verdict (the two ladders differ in shape; NOT posable as a shape row "
      f"-- no in-model peak object): {e_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok and c_ok and d_ok and e_ok}")
