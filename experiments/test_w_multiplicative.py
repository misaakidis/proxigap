"""Refined claim: the gas excess is MULTIPLICATIVE in w at fixed B.

HISTORY.  I first claimed B = w*sqrt(p)/s was a sufficient statistic for the gas
excess R = Lambda_gas/max(1,A).  test_B_order_parameter.py FALSIFIED that: at
fixed B, w=2 sits systematically above w=1 and the gap widens with B (1.2x, 2.1x,
4.8x, 7.9x at B ~ 0.5, 1.0, 1.5, 2.0).  What survived was the MECHANISM -- the
Fourier route needs a saving at every one of p^w frequencies, so the binding
constraint is per-character saving vs the NUMBER of characters, which grows with
w.  (majorization.md's "delta * p^w <= poly, strictly stronger than delta < 1"
says the same thing; I should have checked it before claiming.)

REFINED CLAIM (this file):

    R ~ f(B)^w      -- each additional simultaneous power-sum constraint
                       multiplies the gas excess by a roughly constant factor,
                       at fixed B, with f(1) ~ 2.1.

PRE-REGISTERED TEST.  From the earlier sweep at B ~ 1: R(w=1)=1.07, R(w=2)=2.28,
so the per-w multiplier is ~2.1 and the product form predicts

    R(w=3) ~ 2.28 * 2.1 ~ 4.8       (linear-in-w would give ~3.5; >>8 = super-exp)

OBSERVED (this file): R(w=3) = 4.38 at B=0.96 and 5.29 at B=1.07 -- bracketing
4.8.  Prediction confirmed, out of sample.

A CONFOUND IN MY OWN DIAGNOSTIC, recorded so it is not repeated.  Comparing the
per-w multiplier at FIXED (s,p) does NOT test this claim: B = w*sqrt(p)/s, so
holding (s,p) fixed forces B to ride along with w (0.26 -> 0.52 -> 0.77).  The
1->2 and 2->3 multipliers are then measured at different B and of course differ.
That diagnostic printed "NOT constant"; it is mis-designed, not evidence.

SCOPE -- AND THE MOST IMPORTANT LIMITATION.  Every measurement here sits in the
A >= 1 regime (fibers well populated), because that is where R is meaningful.
The PRIZE regime is the opposite:

    prize: w = eta*s (constant gap eta to capacity), m = (1-delta)s, p ~ s^2
        => A = C(s,m)/p^w ~ 2^{s H(1-delta)} / s^{2 eta s}  <<  1

so max(1,A) = 1 and the open question becomes "is Lambda_max <= poly(s) when the
AVERAGE fiber is astronomically small" -- a needle-in-haystack question, not an
excess-over-average question.  The regime change is real: as w grows at fixed
(s,p), A crashes through 1 and the normalisation switches.  So this refined claim
is established only for A >= 1 and does NOT extrapolate to the open corner.

Worse, small-scale enumeration cannot probe A << 1: there almost all fibers are
empty and Lambda_gas is a small integer, so the answer is trivially "poly" at any
feasible s.  That independently reproduces the program's own wall (findings
Sec 13.3: "uninformative where feasible, infeasible where informative").
"""

import math

from experiments.test_B_order_parameter import fibers

# (s, p, m): chosen so that A >= 1 holds up to w = 3
CONFIGS = [(16, 17, 8), (20, 41, 8), (24, 73, 8)]


def run():
    print("pre-registered: product form R ~ f(B)^w predicts R(w=3) ~ 4.8 at B ~ 1\n")
    print(f"{'s':>4} {'p':>5} {'w':>2} {'B':>6} {'A':>10} {'Lgas':>6} {'R':>8}")
    rows = []
    for s, p, m in CONFIGS:
        for w in (1, 2, 3):
            A = math.comb(s, m) / p ** w
            if A < 1.0:
                continue
            B = w * math.sqrt(p) / s
            _, gas = fibers(p, s, m, w)
            R = gas / max(1.0, A)
            rows.append((s, p, w, B, A, gas, R))
            print(f"{s:4d} {p:5d} {w:2d} {B:6.2f} {A:10.2f} {gas:6d} {R:8.3f}",
                  flush=True)

    print("\nR(w=3) at B ~ 1 vs prediction 4.8:")
    for s, p, w, B, A, gas, R in rows:
        if w == 3:
            print(f"  s={s:3d} p={p:4d}  B={B:.2f}  R={R:.2f}  "
                  f"(raw count {gas}: Poisson noise ~{100/math.sqrt(gas):.0f}%)")

    print("\nNOTE: do NOT read the fixed-(s,p) multiplier as a test of the claim --")
    print("      B rides along with w there.  See the docstring.")
    print("NOTE: all of this is A >= 1.  The prize corner has A << 1; the refined")
    print("      claim does not extrapolate there.")


if __name__ == "__main__":
    run()
