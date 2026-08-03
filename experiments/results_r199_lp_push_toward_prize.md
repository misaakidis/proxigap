# Job 2 of the #139 batch -- pushing AUDIT-199's Delsarte LP chain toward the prize ratio

**Verdict line: the pattern dies, and moves in the wrong direction as n grows.** The plain
Delsarte LP's own certifiable reach in w/m does not shrink toward the prize's 1/127 ~ 0.00787
as n (hence imax) grows -- it grows from ~0.036 at imax=28 up to 0.25-0.5 by imax=32-200. Larger
n makes this numerical technique *worse*, not better, at exactly the small-w end the prize needs.

## What was asked and what happened

The brief: "Using exact-rational evaluation (via the 3F2 term-ratio recurrence if it is more
stable/faster than direct summation): push the audited LP bound chain toward smaller w/m."
The initial plan was a straightforward w/m sweep at increasing n. It hit "LP CERTIFICATION
FAILED" immediately, at n=64 -- the very first cell past AUDIT-199's own half-density range.
Reproducing this same cell by calling `r134_audit_bound_chain.py`'s own unmodified
`my_certify(64, 32, 2)` directly gives the identical failure, ruling out a bug local to the new
script's plumbing. **The real frontier turned out to be numerical, not combinatorial** -- so
the job's shape changed from "how far can the LP sweep go" to "why does it stop, precisely, and
does fixing that move the needle toward the prize."

## The 3F2 speedup (delivered as asked, verified before use)

`eberlein_3f2` implements the terminating 3F2's term-ratio recurrence
(`t_{j+1} = t_j * (j-i)(j-k)(j-k) / [(j+1)(j+d)(j+e)]`, `d=m-i-k+1`, `e=n-m-i-k+1`), giving
O(min(i,k)) work per Eberlein matrix entry instead of the direct sum's fresh binomial
recomputation or R139's own `hyper3f2`'s fresh-Pochhammer-per-term approach. **Equivalence-tested
against the direct sum at 785 cells (0 mismatches)**, including two cells larger than any tested
by R139 or AUDIT-199 -- (48,12) and (64,16) -- before being trusted for anything new. This
speedup only affects Q-matrix *construction* cost; it does not touch the numerical wall below,
which is intrinsic to the float64-LP-then-rationalize method, not the Eberlein evaluation.

## The wall: diagnosed, not just observed

scipy's HiGHS float64 solver still *solves* the LP relaxation cleanly at every n tested up to
200 (status "Optimal" throughout) -- the failure is entirely downstream, in rationalizing that
float solution (`Fraction(x).limit_denominator(10^7..10^10)`) and then verifying it *exactly*
against the true rational Q-matrix. At n=64, half-density, Q-matrix entries reach magnitude
~2.7*10^17 (measured directly: no inf/nan, just genuinely large integers/rationals). Multiplying
a rationalized-but-imprecise dual solution back against entries that large amplifies float64's
~10^-16 relative precision into constraint violations of order 10^6 -- nowhere near the required
>=1 margin. This is float64 running out of significant digits relative to the Q-matrix's own
scale, not ordinary rounding noise, and not a claim that the mathematical certificate fails to
exist.

**A rescaling fix** (substitute `y_k = mu_k * z_k`, dividing the exact factor that explodes each
Q-column's dynamic range out of the LP before casting to float, multiplying it back in only after
solving) buys real but modest headroom:

| method | certifiable up to (half-density, w=1) |
|---|---|
| unscaled (r134's own `my_certify`) | imax=27 (n<=54) |
| rescaled (this file's `y=mu*z` substitution) | imax=28 (n<=56) |

Row/column Ruiz-style rescaling on top of the mu-rescaling was checked separately at n=64: the
float LP still solves fine, but the exact re-verification still fails -- no further headroom
found by that route.

## The frontier scan: does approaching the prize get easier or harder?

For imax > 28, binary-searched (structurally monotone, since `idx=range(d,imax+1)` only shrinks
as d grows) the *smallest* w/m the rescaled method can still certify at each n:

| n | m | imax | min certifiable w | min certifiable w/m |
|---|---|------|--------------------|-----------------------|
| 56 | 28 | 28 | 1 | 0.0357 |
| 64 | 32 | 32 | 8 | 0.25 |
| 80 | 40 | 40 | 11 | 0.275 |
| 100 | 50 | 50 | 16 | 0.32 |
| 128 | 64 | 64 | 32 | 0.5 |
| 160 | 80 | 80 | 29 | 0.3625 |
| 200 | 100 | 100 | 40 | 0.4 |

**Prize ratio: w/m = 4096/520192 = 1/127 ~= 0.00787.** The minimum certifiable ratio does not
trend toward that as n grows -- it jumps an order of magnitude (0.036 -> 0.25+) the moment imax
crosses the numerical wall, then stays in the 0.25-0.5 range through imax=200. The small-w
(small-d) end is exactly where the Q-matrix's highest-magnitude, most ill-conditioned entries
concentrate (the low-i rows), so this is not a coincidence: the wall bites hardest in precisely
the direction the prize needs.

## The feasibility frontier (answering the job's first deliverable)

The plain-LP-then-rationalize method, on this laptop-class toolchain (scipy/HiGHS, no
exact-rational LP solver available), certifies at most **imax=28** (n<=56) at the small-w end.
The prize's imax is ~520,192 -- five to six orders of magnitude beyond anything reached here, and
the frontier scan shows growing n does not close that gap, it widens it. This is a toolchain wall
(float64 has ~15-17 significant decimal digits; Q-matrix magnitude already exceeds that scale by
imax~32), not evidence against the bound's mathematical existence -- a genuinely higher-precision
LP solver (arbitrary-precision simplex, not available in this environment) might reach further,
but that is out of scope for what "laptop resources" delivers here.

## Two frontiers, kept separate (as flagged before running anything)

Everything above is about the **plain Delsarte LP** (inputs n, m, w only -- TOTAL-type, blind to
p). AUDIT-199's actual "28-win" object is the **full arithmetic-restricted chain**, which
additionally needs `achievable_bruteforce`'s brute-force i-subset enumeration -- exponential in
n regardless of Eberlein-evaluation speed, and was **not** re-run here (n=200 alone would be
combinatorially infeasible to brute-force). AUDIT-199's own already-banked characterization is
reused unchanged, not re-derived: exactness is 0/13 at w/m<=0.25, 7/23 at 0.25<w/m<=0.5, 11/14 at
w/m>0.5; smallest w/m tested by that chain is 1/8; the prize sits sixteen times further into the
small-w corner than anything tested there.

## Verdict (as asked, plainly)

**Does the 28-win pattern persist, strengthen, or die on approach to the prize ratio?** For the
plain LP's own tightness: it **dies**, and does so while moving in the wrong direction -- growing
n makes the numerically-certifiable w/m *larger*, not smaller, so this route does not close the
gap to 1/127. Combined with AUDIT-199's own already-banked finding (the full chain's exactness is
concentrated at w/m>0.5 and is 0/13 at w/m<=0.25), this is a second, independent signal
converging on the same conclusion: the LP-certificate route gets harder, not easier, on approach
to the prize. This is a bound-ledger entry, not a route -- no claim is made about harith itself.

## Files

- `experiments/r199_lp_push_toward_prize.py` -- the script (equivalence test, wall diagnosis,
  frontier scan, verdict)
- `experiments/results_r199_lp_push_toward_prize.json` -- full data (all rows, both scans)
