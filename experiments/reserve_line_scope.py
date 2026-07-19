"""The A=1 contour is the reserve law -- and it fences off every feasible experiment.

TWO FACTS, both checked below.

(1) The annealed threshold A = 1 IS the corpus reserve law.
    A = C(s,m)/p^w with m = (rho+eta)s, w = eta*s gives

        A >= 1   <=>   H2(rho + eta) >= eta * log2(p)

    Solving for eta reproduces H2(rho)/log2(q) to 3-4 digits at every deployed
    field (KoalaBear/BabyBear/M31 0.03216 vs 0.03226; Goldilocks 0.01561 vs
    0.01562; BN254 0.00394 vs 0.00394).  This is a rederivation, not a new
    result -- the reserve law was derived in the corpus from "entropy vs
    resolution", log2 C(n,t) < w log2 q, which is literally the A<1 condition.
    It does give the law a cleaner reading: THE RESERVE BOUNDARY IS THE ANNEALED
    THRESHOLD, and it separates two structurally different questions:

        eta < eta*  (near capacity, A > 1): excess over a LARGE average.
        eta > eta*  (bulk of hard zone, A < 1): is ANY fiber poly when the
                    average fiber is essentially zero?  (needle in haystack)

(2) FEASIBLE ENUMERATION CANNOT CROSS THE LINE.  The gas excess ratio
    R = Lambda_gas / max(1,A) is only informative when A >= 1: once A << 1 almost
    every fiber is empty, Lambda_gas is a small integer, and "is it poly?" is
    trivially yes at any enumerable s.  But A >= 1 is exactly the near-capacity
    side.  So brute-force enumeration is STRUCTURALLY CONFINED to the region
    where fixed-w tilted-Halash already closes the problem, and can never probe
    the open bulk.

    Every configuration in test_B_order_parameter.py / test_w_multiplicative.py
    has A >= 1.83 and eta comfortably below eta* -- confirmed in the table below.
    So those results (including the confirmed multiplicative-in-w refinement)
    are established only in the CLOSED region.

CONSEQUENCE FOR METHOD.  This is a sharp, quantitative form of the program's own
wall (findings Sec 13.3: "uninformative where feasible, infeasible where
informative").  It predicts that no amount of enumeration at feasible s will bear
on (K), and says why in coordinates: the feasibility constraint (A>=1) and the
open problem (A<1) are on opposite sides of the reserve line.  Evidence about the
open corner has to come from structure (monodromy / (V)), not from measurement.
"""

import math


def H2(x):
    return 0.0 if x in (0.0, 1.0) else -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def eta_star(rho, log2p):
    """gap-to-capacity at which A = 1, i.e. H2(rho+eta) = eta*log2 p."""
    lo, hi = 1e-9, 1 - rho - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if H2(rho + mid) >= mid * log2p:
            lo = mid
        else:
            hi = mid
    return lo


def main():
    print("(1) A=1 contour vs the reserve law H2(rho)/log2 q   [rho = 1/2]")
    print(f"{'field':>12} {'log2 p':>7} {'eta* (A=1)':>11} {'reserve law':>12} {'rel.diff':>9}")
    for name, log2p in [("KoalaBear", 31), ("BabyBear", 31), ("Goldilocks", 64),
                        ("M31", 31), ("BN254", 254)]:
        es, res = eta_star(0.5, log2p), H2(0.5) / log2p
        print(f"{name:>12} {log2p:7d} {es:11.5f} {res:12.5f} {abs(es-res)/res:9.4f}")

    print("\n(2) where the feasible experiments sit (all must have A >= 1 to be"
          " informative)")
    print(f"{'s':>4} {'p':>5} {'m':>3} {'w':>2} {'rho':>6} {'eta':>7} {'eta*':>7} "
          f"{'A':>9} {'side':>21}")
    for s, p, m, w in [(24, 73, 8, 1), (24, 73, 8, 2), (24, 73, 8, 3),
                       (20, 41, 8, 3), (16, 17, 8, 3), (24, 601, 8, 2)]:
        k = m - w
        rho = k / s
        eta = (1 - rho) - (1 - m / s)
        A = math.comb(s, m) / p ** w
        es = eta_star(rho, math.log2(p))
        side = "near-capacity (A>1)" if A >= 1 else "OPEN bulk (A<1)"
        print(f"{s:4d} {p:5d} {m:3d} {w:2d} {rho:6.3f} {eta:7.4f} {es:7.4f} "
              f"{A:9.2f} {side:>21}")

    print("\n=> every feasible config is on the CLOSED (near-capacity) side.")
    print("   The open corner (A<1) is unreachable by enumeration, by construction.")


if __name__ == "__main__":
    main()
