#!/usr/bin/env python3
"""THE WEIGHTED WALL: exact arithmetic for the damage-graded form of the wall.

Frame (all banked):
  - list budget at the top grid point j = 520192:  eps* |F| = 2^-128 p
  - comb/coset family there: Lambda = C(127,64) = 2^123.171  (ACC staircase / Cor C.7)
  - fibre inflation at the extremal syndrome sigma(c0): the colliding classes are
    the ternary points of the coset c0 + L_p (measured at m=16: this IS the
    inflation, exactly), and a colliding class of odd weight t contributes
    f_t = C(m - t, (m+1-t)/2) codewords (f_1 = C(127,64) is the main term).
  - theta/Gaussian shell bound (same constant as the banked 2^37.8 full-cube
    bound, Theta* ~ 1):  #{x in L_p : ||x||^2 <= q}  <=  exp(pi q / p^(2/m)).
  - every nonzero x in L_p has a full 256-orbit under the signed shifts <S>
    (S^k x = x forces zeta^k = 1), and the orbit preserves ||x||^2.

Outputs:
  1. THE NEW FLOOR: N_{<=q}(L_p) = 0 for all q with exp(pi q/p^(2/m)) < 256
     -> lambda_1(L_p)^2 >= 28 at the critical rung (was: 16, the sparsity floor).
  2. THE DAMAGE-THETA SUM: total inflation <= sum over odd t of
     shellcount((sqrt(t)+1)^2) * f_t, with t >= (sqrt(q0)-1)^2.
  3. MARGIN SWEEP over log2 p in [251.17, 256]: leftover(p) vs damage bound.
  4. UNION-BOUND AUDIT of the unweighted wall (uniform damage pricing):
     where E[#violating primes] crosses 1 -- the origin of 2^252.15.
  5. m=16 VALIDATION against the measured exceptional-primes data.
"""
from math import comb, log2, exp, pi, sqrt, log

M = 128
LOG2E = log2(exp(1))
L_COSET = comb(127, 64)                     # the comb main term f_1


def f(t, m=M):
    """damage of an odd-weight-t colliding class: C(m-t, (m+1-t)/2)."""
    if t % 2 == 0 or t > m:
        return 0
    return comb(m - t, (m + 1 - t) // 2)


def shell(q, l2p, m=M):
    """theta bound on #{x in L_p : ||x||^2 <= q} (Theta* ~ 1, s = p^(1/m))."""
    p2m = 2.0 ** (2.0 * l2p / m)
    return exp(pi * q / p2m)


def floor_q(l2p, quantum=256, m=M):
    """largest q with shell(q) < quantum  ->  lambda_1^2 >= q+1."""
    q = 0
    while shell(q + 1, l2p, m) < quantum:
        q += 1
    return q + 1


def damage_bound_log2(l2p, m=M):
    """log2 of the damage-theta sum, with the triangle shift ||x|| <= sqrt(t)+1."""
    q0 = floor_q(l2p, 256, m)               # lambda_1^2 >= q0
    tmin = (sqrt(q0) - 1.0) ** 2            # wt(c) >= (||x|| - 1)^2
    total = 0.0
    terms = []
    t = int(tmin)
    if t % 2 == 0:
        t += 1
    while t <= m - 1:
        cnt = shell((sqrt(t) + 1.0) ** 2, l2p, m)
        d = cnt * f(t, m)
        if d > 0:
            total += d
            if len(terms) < 6:
                terms.append((t, log2(cnt), log2(f(t, m)), log2(d)))
        t += 2
    return log2(total), q0, tmin, terms


def main():
    print("=" * 78)
    print("PART 1 -- exact ingredients")
    print("=" * 78)
    print(f"  log2 C(127,64)  = {log2(L_COSET):.4f}   (comb main term f_1)")
    print(f"  entropy threshold p0 = 2^128*C(127,64):  log2 p0 = {128 + log2(L_COSET):.4f}")
    for t in (17, 19, 21, 27, 65, 85):
        if f(t):
            print(f"  f_{t:<3d} = C({M-t},{(M+1-t)//2})  log2 = {log2(f(t)):8.3f}")

    print()
    print("=" * 78)
    print("PART 2 -- the new floor from theta shells + orbit quantization")
    print("=" * 78)
    for l2p in (251.171, 252.15, 254.0, 256.0):
        q0 = floor_q(l2p)
        print(f"  log2 p = {l2p:7.3f}:  p^(2/m) = {2**(2*l2p/M):7.3f},  "
              f"shell({q0-1}) = {shell(q0-1, l2p):7.1f} < 256 <= shell({q0}) = "
              f"{shell(q0, l2p):7.1f}   ->  lambda_1^2 >= {q0}")
    print("  (banked sparsity floor was 16; the no-go lambda_1^2 >= 121 stays out of reach:")
    print(f"   shell(120) at 252.15 = 2^{log2(shell(120,252.15)):.1f} -- consistent with ACC.THETA.FLOOR)")

    print()
    print("=" * 78)
    print("PART 3 -- the damage-theta sum and the margin sweep")
    print("=" * 78)
    dmg, q0, tmin, terms = damage_bound_log2(252.15)
    print(f"  at the critical rung (log2 p = 252.15): floor q0 = {q0}, t >= {tmin:.1f}")
    print(f"  leading terms (t, log2 shell, log2 f_t, log2 damage):")
    for row in terms:
        print(f"     t={row[0]:3d}   {row[1]:6.2f} + {row[2]:8.2f} = {row[3]:8.2f}")
    print(f"  TOTAL damage bound: 2^{dmg:.2f}")
    print()
    print(f"  {'log2 p':>8} {'leftover=eps*p-C':>18} {'damage':>9} {'MARGIN':>8}")
    for l2p in (251.171, 251.3, 251.5, 252.0, 252.15, 253.0, 254.0, 256.0):
        left = 2.0**(l2p - 128) - L_COSET
        dmg, q0, _, _ = damage_bound_log2(l2p)
        lm = log2(left) if left > 0 else float("-inf")
        print(f"  {l2p:8.3f} {lm:18.3f} {dmg:9.2f} {lm - dmg:8.2f}")
    # exact crossover
    lo, hi = 251.171, 253.0
    for _ in range(60):
        mid = (lo + hi) / 2
        left = 2.0**(mid - 128) - L_COSET
        dmg, _, _, _ = damage_bound_log2(mid)
        if left > 0 and log2(left) > dmg:
            hi = mid
        else:
            lo = mid
    print(f"\n  provable-side sliver: argument closes for log2 p > {hi:.4f}")
    print(f"  i.e. p > p0 * (1 + 2^{log2(2**(hi-128)/L_COSET - 1):.2f})"
          f"   [relative width 2^{log2(2**(hi-128)/L_COSET - 1):.2f}]")

    print()
    print("=" * 78)
    print("PART 4 -- union-bound audit of the UNWEIGHTED wall (uniform pricing)")
    print("=" * 78)
    l23m = 128 * log2(3)                      # log2 3^128 = 202.88
    print(f"  uniform damage pricing M_v = leftover(252.15)/1024 = "
          f"2^{log2(2.0**124.15 - L_COSET) - 10:.2f}")
    Mv = (2.0**124.15 - L_COSET) / 1024
    print(f"  B(p) = leftover(p)/M_v; orbit rate mu(p) = 3^128/(256 p)")
    print(f"  {'log2 p':>8} {'B(p)':>10} {'orbits k':>9} {'log2 P(viol)':>13} "
          f"{'log2 #primes/oct':>17} {'log2 E[bad]':>12}")
    from math import lgamma
    for l2p in (251.3, 251.7, 252.0, 252.14, 252.5, 253.0):
        left = 2.0**(l2p - 128) - L_COSET
        B = left / Mv
        k = max(1, int(B // 256) + 1)         # orbits needed to violate
        lmu = l23m - 8 - l2p                  # log2 mu
        lP = k * lmu - lgamma(k + 1) / log(2) # log2 mu^k/k!
        lprimes = l2p - 19 - log2(l2p * log(2))  # primes = 1 mod 2^20 per octave
        print(f"  {l2p:8.2f} {B:10.1f} {k:9d} {lP:13.1f} {lprimes:17.1f} "
              f"{lP + lprimes:12.1f}")
    print("  -> E[bad] crosses 1 near log2 p = 252.14: the 'critical rung' is the")
    print("     heuristic safety boundary of the UNIFORM pricing, not of the wall itself.")

    print()
    print("=" * 78)
    print("PART 5 -- m=16 validation against measured data (exceptional-primes note)")
    print("=" * 78)
    m16 = 16
    for lp, tag in ((log2(2.0e6), "p ~ 2.0e6 (lambda=21.5 window)"),):
        q0 = floor_q(lp, quantum=32, m=m16)   # orbit quantum 2m = 32
        print(f"  {tag}: p^(2/m) = {2**(2*lp/m16):.3f}, predicted floor "
              f"lambda_1^2 >= {q0}  |  MEASURED min support = 7  "
              f"({'TIGHT MATCH' if q0 == 7 else 'mismatch'})")
        # damage-theta inflation prediction vs measured 1.0031x..1.0802x
        f1 = comb(m16 - 1, m16 // 2)          # 6435
        tmin = (sqrt(q0) - 1.0) ** 2
        tot = 0.0
        t = int(tmin)
        if t % 2 == 0:
            t += 1
        while t <= m16 - 1:
            cnt = shell((sqrt(t) + 1.0) ** 2, lp, m16)
            tot += cnt * (comb(m16 - t, (m16 + 1 - t) // 2) if t % 2 else 0)
            t += 2
        print(f"  predicted max inflation <= 1 + {tot:.1f}/{f1} = {1 + tot/f1:.3f}"
              f"  |  MEASURED max = 1.0802  "
              f"({'BOUND HOLDS' if 1 + tot/f1 >= 1.0802 else 'VIOLATED'})")

    print()
    print("=" * 78)
    print("PART 6 -- the heuristic sliver (where uniform delta* fails, if it does)")
    print("=" * 78)
    fmax = f(19)                               # largest damage a real collision can do
    rel = log2(fmax / L_COSET)
    print(f"  single-collision max damage f_19 = 2^{log2(fmax):.2f}; "
          f"sliver relative width 2^{rel:.2f}")
    lam19 = log2(comb(M, 19)) + 19 - 251.171   # E[# wt<=19 ternary in the coset]
    lprimes = 251.171 + rel - 19 - log2(251 * log(2))
    print(f"  E[wt<=19 collision per prime] = 2^{lam19:.1f}; "
          f"primes in sliver = 2^{lprimes:.1f}; E[bad primes] = 2^{lam19 + lprimes:.1f}")


if __name__ == "__main__":
    main()
