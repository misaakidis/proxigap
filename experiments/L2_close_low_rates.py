#!/usr/bin/env python3
r"""CLOSING L2 AT rho = 1/8 AND 1/16.

The first pass (experiments/L2_gamma_distinctness.py) left rho = 1/8 and 1/16 short by 13 and
46 bits.  BOTH SHORTFALLS WERE ARTEFACTS OF A LOOSE COUNT.  Three corrections, in order of size.

--------------------------------------------------------------------------------------------
(1) THE DIFFERENCE SET IS FAR SMALLER THAN {-2,...,2}^d  [worth ~40 bits at rho = 1/8]

    eta = eps - eps' with |supp eps|, |supp eps'| <= s_max.  For beta in supp(eta), either
    exactly one of eps_beta, eps'_beta is nonzero (|eta_beta| = 1) or BOTH are nonzero with
    opposite signs (|eta_beta| = 2).  Writing t = |supp eta| and a = #{|eta_beta| = 2},
    and b1/b2 for the coords where only eps / only eps' is nonzero,
        t = a + b1 + b2,   a + b1 <= s_max,   a + b2 <= s_max
    and therefore
                            *** t + a  <=  2 s_max ***
    In particular a = 0 once t = 2 s_max: two disjointly-supported sparse vectors can only
    differ by a {-1,0,1} vector.  The naive bound sum_t C(d,t) 4^t ignores this completely.
    Correct count, with u sign-free coordinates (the |eta| = 2 slots must lie in U):
        #{eta : (t,a)}  =  C(u,a) * C(L-a, t-a) * 2^t,        ||eta||^2 = t + 3a.

--------------------------------------------------------------------------------------------
(2) THE GENERATOR IS OURS TO CHOOSE  [worth log2 phi(N) = 7 or 8 bits]

    p splits completely in Z[zeta_N] into d = phi(N) primes, one per primitive N-th root w.
    The ladder works with ANY generator: relabelling mu_N by w -> w^u permutes which subsets B
    we use, not the construction.  So p is GOOD as soon as SOME prime above p misses D.  Hence
        p bad  ==>  every one of the d primes above p meets D \ {0}  ==>  I(p) >= d,
    where I(p) counts incidences (eta, P) with x_eta in P.  Summing incidences,
        #bad p  <=  (1/d) * sum_{eta in D} nu(eta),      nu(eta) := #{P : x_eta in P}.

--------------------------------------------------------------------------------------------
(3) nu IS AN INTEGER, AND IS OFTEN ZERO  [worth ~1 bit, and it is free]

    Each prime P over a rational prime p > 2^{B-1} containing x_eta contributes a factor >=
    2^{B-1} to |N(x_eta)| <= (||eta||^2)^{d/2}.  So nu(eta) <= floor( (d/2) log2||eta||^2 /
    (B-1) ) -- an integer, and ZERO whenever (||eta||^2)^{d/2} < 2^{B-1}, i.e. when eta is
    short enough that no admissible prime can possibly divide its norm.

--------------------------------------------------------------------------------------------
FAMILY.  Fix a support set S of size L <= d, a sign pattern sigma on S, and U subset S of size
u where the sign is free:
    E = {eps : supp(eps) subset S, |supp| = s <= s_max, s = r mod 2,
               eps_beta in {0, sigma_beta} for beta not in U, in {-1,0,1} for beta in U}.
Restricting the support is FREE at low rate (eps is sparse anyway) and shrinks D a lot.

VERDICT: log2|E| - log2(1 + K) > B - 128, with K the (Markov-inflated) kernel size.
"""
import math
from math import log2

_LG = math.lgamma


def logC(n, k):
    if k < 0 or k > n or n < 0:
        return float("-inf")
    return (_LG(n + 1) - _LG(k + 1) - _LG(n - k + 1)) / math.log(2)


def lse(terms):
    """log2 of a sum given the log2 of each term."""
    terms = [x for x in terms if x > float("-inf")]
    if not terms:
        return float("-inf")
    M = max(terms)
    return M + log2(sum(2.0 ** (x - M) for x in terms))


def log_admissible_primes(B, nbits=20):
    lo, hi = 2 ** (B - 1), 2 ** B
    phi = 2 ** (nbits - 1)
    return log2(hi / (phi * math.log(hi)) - lo / (phi * math.log(lo)))


def logE(L, u, smax, parity):
    return lse([logC(u, i) + i + logC(L - u, s - i)
                for s in range(parity, smax + 1, 2)
                for i in range(0, min(u, s) + 1)])


def log_bad_incidences(L, u, smax, d, B):
    """log2 sum_{eta in D\\{0}} nu(eta), using t + a <= 2 s_max and ||eta||^2 = t + 3a."""
    terms = []
    for t in range(1, min(L, 2 * smax) + 1):
        for a in range(0, min(t, u, 2 * smax - t) + 1):
            w2 = t + 3 * a
            nu = int((d / 2) * log2(w2) / (B - 1)) if w2 > 1 else 0
            if nu <= 0:
                continue
            terms.append(logC(u, a) + logC(L - a, t - a) + t + log2(nu))
    return lse(terms)


def best_family(rho, N, B, nbits=20, min_conf=8.0, coarse=8):
    """Best family subject to the bad-prime fraction being at most 2^-min_conf.

    NOTE: without min_conf the optimiser happily returns a family whose bad fraction is
    2^-0.0 -- technically 'a positive fraction of primes is good' but vacuous.  The
    confidence must be a CONSTRAINT, not a free parameter.
    """
    d, r = N // 2, int(rho * N) + 1
    smax = min(r, 2 * d - r, d)
    logP = log_admissible_primes(B, nbits)
    need = B - 128
    best = None

    def score(L, u):
        if u > L or L > d:
            return None
        lE = logE(L, u, smax, r % 2)
        if lE == float("-inf"):
            return None
        lI = log_bad_incidences(L, u, smax, d, B)
        logbadfrac = (lI - log2(d)) - logP          # fraction of primes that are bad
        if logbadfrac > -min_conf:                  # confidence too weak -- reject outright
            return None
        return (lE, lE, lI, logbadfrac, L, u)       # union bound: Psi injective on E

    grid = [(L, u) for L in range(coarse, d + 1, coarse) for u in range(0, L + 1, coarse)]
    grid += [(d, d), (d, 0)]
    for L, u in grid:
        s = score(L, u)
        if s and (best is None or s[0] > best[0]):
            best = s
    # refine around the coarse optimum
    L0, u0 = best[4], best[5]
    for L in range(max(1, L0 - coarse), min(d, L0 + coarse) + 1):
        for u in range(max(0, u0 - coarse), min(L, u0 + coarse) + 1):
            s = score(L, u)
            if s and s[0] > best[0]:
                best = s
    img, lE, lI, lbf, L, u = best
    return dict(d=d, r=r, smax=smax, L=L, u=u, logE=lE, logI=lI, logbadfrac=lbf,
                logP=logP, img=img, need=need, margin=img - need)


def main():
    print("=" * 104)
    print("L2 AT ALL FOUR PRIZE RATES, WITH THE CORRECTED DIFFERENCE-SET COUNT")
    print("=" * 104)
    RUNGS = [(0.5, 256), (0.25, 256), (0.125, 256), (0.0625, 512)]
    for B, conf in ((255, 8.0), (256, 8.0), (256, 20.0)):
        print(f"\n  p in (2^{B-1}, 2^{B}),  2^20 | p-1,  need log2|image| > {B - 128}"
              f"   [demanding bad fraction <= 2^-{conf:.0f}]")
        print(f"    {'rho':>7} {'N':>5} {'d':>4} {'r':>4} {'L':>4} {'u':>4} {'log2|E|':>9}"
              f" {'log2 bad':>9} {'log2 P':>8} {'bad frac':>10} {'log2 img':>9}"
              f" {'MARGIN':>8}  verdict")
        for rho, N in RUNGS:
            a = best_family(rho, N, B, min_conf=conf)
            if a is None:
                print(f"    {rho:>7.4f} {N:>5}   -- no family meets the confidence bar --")
                continue
            print(f"    {rho:>7.4f} {N:>5} {a['d']:>4} {a['r']:>4} {a['L']:>4} {a['u']:>4}"
                  f" {a['logE']:>9.1f} {a['logI'] - log2(a['d']):>9.1f} {a['logP']:>8.1f}"
                  f" {'2^%.1f' % a['logbadfrac']:>10} {a['img']:>9.1f}"
                  f" {a['margin']:>8.1f}  {'FIRES' if a['margin'] > 0 else 'short'}")

    print("\n" + "=" * 104)
    print("WHERE THE OLD SHORTFALL WENT  (rho = 1/8, N = 256, B = 256, full family L = u = d)")
    print("=" * 104)
    d, smax = 128, 33
    naive = lse([logC(d, t) + 2 * t for t in range(1, 2 * smax + 1)])
    exact = lse([logC(d, a) + logC(d - a, t - a) + t
                 for t in range(1, 2 * smax + 1)
                 for a in range(0, min(t, 2 * smax - t) + 1)])
    print(f"  naive  |D| <= sum_t C(128,t) 4^t                  = 2^{naive:.1f}")
    print(f"  exact  |D| <= sum_{{t,a: t+a<=66}} C(u,a)C(L-a,t-a)2^t = 2^{exact:.1f}")
    print(f"  ==> correction (1) alone is worth {naive - exact:.1f} bits")
    print(f"  ==> correction (2) is worth a further log2(phi(N)) = {log2(d):.1f} bits")


if __name__ == "__main__":
    main()
