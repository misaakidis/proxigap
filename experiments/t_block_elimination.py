#!/usr/bin/env python3
"""t-BLOCK ELIMINATION: an unconditional Lambda_max bound that generalises IT.INJECTIVITY.

THEOREM.  Let n = 2^v, w < n, d_0 = least power of two exceeding w, B = n/d_0, and m >= w.
Let t be the largest integer with floor(t*m/B) <= w.  Then

        Lambda_max(m, w)  <=  C(B, t) * 2^{(B-t) d_0} .

PROOF.  Fix z and let M be in the fibre.  Order the B blocks by occupancy s_1 <= ... <= s_B
(ties by index).  The average of the t smallest is at most the overall average, so the t
least-occupied blocks hold  u = s_1 + ... + s_t <= floor(t*m/B) <= w  elements in total.  Let
U be their union and R = M \\ U.  Then |U| = m - |R| is determined by R, and for r = 1..w

        p_r(U)  =  z_r - p_r(R) ,

so p_1(U), ..., p_{|U|}(U) are known (|U| <= w).  Newton's identities (p > |U|) give
e_1(U), ..., e_{|U|}(U), hence sigma_U, hence U.  So M is determined by the choice of which t
blocks are the least-occupied (at most C(B,t)) together with R, a subset of the remaining
B - t blocks (at most 2^{(B-t) d_0}).  []

t = 1 is IT.INJECTIVITY's Lambda_max <= 2^{n - d_0}.  The content is t >= 2, which needs
t*m/B <= w, i.e. roughly  t <= B*gamma/(rho+gamma) ~ 1/(2(rho+gamma)) -- so LOW RATE at fixed
gap.  The bound is then ~ 2^{n(1 - 2 gamma t)} ~ 2^{n rho/(rho+gamma)}, still exponential: this
is NOT the milestone.  It is a real unconditional improvement in a region that is strictly
below Johnson, and it is arithmetic (it uses the binomial factorisation of X^n - 1), so it is
not blocked by the GV = Johnson metric cap.

Usage:
    python3 experiments/t_block_elimination.py
"""

import math


def d0_B(w, n):
    d0 = 1
    while d0 <= w:
        d0 *= 2
    return d0, n // d0


def t_of(B, m, w):
    t = 0
    while t + 1 <= B and (t + 1) * m // B <= w:
        t += 1
    return t


def bound(n, m, w):
    d0, B = d0_B(w, n)
    t = t_of(B, m, w)
    return t, d0, B, math.comb(B, t) * 2 ** ((B - t) * d0)


def johnson(rho):
    return math.sqrt(rho) - rho


def main():
    print("=" * 100)
    print("t-block elimination:  Lambda_max <= C(B,t) 2^{(B-t) d_0},  t = max{t : floor(tm/B) <= w}")
    print("t = 1 is the known IT.INJECTIVITY bound 2^{n-d_0}.  Where does t >= 2 happen BELOW Johnson?")
    print("=" * 100)
    print(f"{'n':>5} {'k':>4} {'w':>4} {'m':>4} {'rho':>6} {'gamma':>7} {'Johnson':>8} "
          f"{'B':>2} {'t':>2} {'log2 bound':>11} {'log2 IT.INJ':>12} {'log2 C(n,m)':>12} "
          f"{'gain vs best known':>19}")
    best = []
    for n in (64, 256, 1024):
        for w in range(2, n // 2):
            d0, B = d0_B(w, n)
            if B != 4:
                continue
            for k in range(1, n):
                m = k + w
                if m >= n:
                    continue
                rho, gam = k / n, w / n
                if gam >= johnson(rho):
                    continue
                t, d0, B, bd = bound(n, m, w)
                if t < 2:
                    continue
                lb, li = math.log2(bd), (n - d0)
                lt = math.log2(math.comb(n, m))
                best.append((n, k, w, m, rho, gam, t, lb, li, lt))
    # report the strongest few per n, and the whole picture at n = 1024
    seen = {}
    for r in best:
        key = (r[0], r[6])
        if key not in seen or r[7] < seen[key][7]:
            seen[key] = r
    for r in sorted(seen.values()):
        n, k, w, m, rho, gam, t, lb, li, lt = r
        print(f"{n:>5} {k:>4} {w:>4} {m:>4} {rho:>6.3f} {gam:>7.4f} {johnson(rho):>8.4f} "
              f"{4:>2} {t:>2} {lb:>11.1f} {li:>12.1f} {lt:>12.1f} {min(li, lt) - lb:>19.1f}")
    print(f"\n  {len(best)} (n,k,w) points below Johnson with t >= 2 at B = 4.")
    print("  'gain vs best known' is bits saved over min(IT.INJECTIVITY 2^{n-d_0}, trivial C(n,m)).")
    print("  Note 2^{n-d_0} is WORSE than trivial at low rate, so the honest baseline is the min.")
    print("  Asymptotically the bound is 2^{n rho/mu} with mu = rho+gamma, and it beats the")
    print("  trivial 2^{n H(mu)} exactly when gamma/mu > 1 - H(mu) -- a wide region below Johnson.")
    print("\n  The bound is ~2^{n rho/(rho+gamma)}: it degenerates to trivial as rho grows and")
    print("  reaches 2^{n/4} only at t = 3, which needs 3 rho <= gamma. It is exponential")
    print("  everywhere, so it does NOT reach the milestone (poly(n)).")


if __name__ == "__main__":
    main()
