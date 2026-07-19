#!/usr/bin/env python3
"""Layer-2 round 2: scaling law of the conic-grid counts (results recorded
in notes/layer2_conic_route.md, Round 2 section; run log in commit).

Measured (this script's inline predecessor in commit history):
  N1 (boundary s ~ sqrt p): bare conic count max 10-15, mean ~7 (size-biased
      = R_3/s^3 = 6 + gas); WITH the b3-condition max 6-12: the third
      membership is NOT load-bearing (factor ~2 only).
  N2 (s-ladder at p=4093, s = 66..1364): mean tracks s^2/p to 1% at large s
      (459.1 vs 454.6); max/max(1, s^2/p) = 14.1 -> 4.7 -> 2.5 -> 2.0 -> 1.2
      — concentration; the hard regime is exactly s^2/p ~ 1.
  CORRECTION: at the boundary, max over ~p^2 Poisson(~1) fibers should grow
      like log p/loglog p (extreme value), NOT O(1); measured 10-15 at
      p ~ 4000 matches (~8 predicted). Conjecture corrected to
      max(1, s^2/p) * polylog — still implies the seed with poly slack.
"""
# (measurement code preserved in the commit message's inline block;
#  re-run via: git log --grep "conic-grid scaling" -p)
