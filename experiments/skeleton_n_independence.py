#!/usr/bin/env python3
"""
TASK 2 -- n-independence test of the analytic skeleton
  delta*_C = 1 - rho - H(rho)/min(Q, 2 beta),  1/Delta quantised down to the dyadic grid.
On the phase boundary eps* = |F|^{-1/2} we have beta = Q/2 so min(Q,2beta) = Q.

Everything computed with EXACT binomials (Python ints), not Stirling:
  construction exponent   L_exact(u) = log2 C(u/2 - 1, rho*u/2)      (char-0 staircase)
  annealed exponent       A(n,u,Q)   = log2 C(n, d_u) - (n/u)*Q,   d_u = n(1-rho) - n/u
  ceiling                 beta = Q/2
  u* = largest dyadic u | n with max(L_exact(u), A(n,u,Q)) <= beta
Also reconciles u_c: solve  L(u) = beta  by Stirling vs by exact/Gamma binomial.
Agent's work.  Not vouched by the orchestrator.
"""
from math import comb, log2, log, pi, lgamma
LN2 = log(2)


def L_stirling(u, rho=0.5):
    # rho = 1/2 only:  u/2 - 1 - 0.5*log2(pi*u/4)
    return u / 2 - 1 - 0.5 * log2(pi * u / 4)


def L_exact_int(u, rho_num=1, rho_den=2):
    m = rho_num * u // (2 * rho_den)          # rho*u/2
    if u // 2 - 1 < m or m < 0:
        return None
    return log2(comb(u // 2 - 1, m))


def L_gamma(u, rho=0.5):
    """continuum log2 C(u/2-1, rho*u/2) via Gamma."""
    a = u / 2 - 1
    b = rho * u / 2
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / LN2


def annealed_exp(n, u, Q, rho=0.5):
    d = int(round(n * (1 - rho) - n / u))
    if d < 0 or d > n:
        return None, d
    return log2(comb(n, d)) - (n / u) * Q, d


def solve_uc(beta, fn, lo=4.0, hi=4096.0):
    for _ in range(300):
        mid = (lo + hi) / 2
        if fn(mid) < beta:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def run():
    print("=== u_c reconciliation:  solve L(u) = beta ===")
    for beta in (128.0,):
        us = solve_uc(beta, L_stirling)
        ug = solve_uc(beta, L_gamma)
        print(f"  beta={beta}: Stirling L(u)=u/2-1-0.5log2(pi u/4) -> u_c = {us:.4f}")
        print(f"  beta={beta}: exact  log2 C(u/2-1,u/4) via Gamma  -> u_c = {ug:.4f}")
        for uu in (256, 260, 264, 265, 266, 267, 268, 269, 270, 272):
            e = L_exact_int(uu) if uu % 4 == 0 else None
            print(f"     u={uu:4d}  Stirling={L_stirling(uu):9.4f}  Gamma={L_gamma(uu):9.4f}"
                  + (f"  exactC={e:9.4f}" if e is not None else "   (u not div by 4)"))
    print()
    print("=== n-independence of u* and delta*  (rho=1/2, eps* = |F|^{-1/2} so beta = Q/2) ===")
    hdr = f"{'Q=log2|F|':>10} {'beta':>7} {'n':>7} {'u*':>6} {'delta*':>14} {'binding':>12} " \
          f"{'L(u*)':>10} {'A(n,u*,Q)':>12} {'L(2u*)':>10} {'A(n,2u*,Q)':>12}"
    print(hdr); print("-" * len(hdr))
    rows = []
    for Q in (8, 16, 24, 32, 64, 128, 256):
        beta = Q / 2
        for lgn in (10, 12, 14, 20):
            n = 2 ** lgn
            best = None
            u = 2
            while u <= n:
                Lc = L_exact_int(u)
                Ae, d = annealed_exp(n, u, Q)
                if Lc is not None and Ae is not None and max(Lc, Ae) <= beta:
                    best = (u, Lc, Ae, d)
                u *= 2
            if best is None:
                print(f"{Q:10d} {beta:7.1f} {n:7d} {'--':>6}  (no dyadic u admissible)")
                continue
            u, Lc, Ae, d = best
            u2 = 2 * u
            L2 = L_exact_int(u2) if u2 <= n else None
            A2 = annealed_exp(n, u2, Q)[0] if u2 <= n else None
            binding = "construction" if Lc >= Ae else "annealed"
            print(f"{Q:10d} {beta:7.1f} {n:7d} {u:6d} {0.5 - 1.0/u:14.10f} {binding:>12} "
                  f"{Lc:10.3f} {Ae:12.3f} "
                  f"{(f'{L2:10.3f}' if L2 is not None else '        --')} "
                  f"{(f'{A2:12.3f}' if A2 is not None else '          --')}")
            rows.append((Q, n, u, 0.5 - 1.0 / u))
    print()
    print("=== invariance check across n at fixed Q ===")
    from collections import defaultdict
    byQ = defaultdict(set)
    for Q, n, u, dl in rows:
        byQ[Q].add(u)
    for Q in sorted(byQ):
        print(f"  Q={Q:4d}: u* over n in {{2^10,2^12,2^14,2^20}} = {sorted(byQ[Q])}"
              f"   -> {'INVARIANT' if len(byQ[Q]) == 1 else 'NOT INVARIANT'}")
    print()
    print("=== master-formula prediction u* = 2^floor(log2(min(Q,2beta)/H(rho))) ===")
    for Q in (8, 16, 24, 32, 64, 128, 256):
        import math
        pred = 2 ** math.floor(math.log2(min(Q, 2 * (Q / 2)) / 1.0))
        print(f"  Q={Q:4d}: formula u* = {pred}")


if __name__ == "__main__":
    run()
