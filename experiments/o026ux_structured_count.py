#!/usr/bin/env python3
"""
o026ux — the structured count as one parametric formula: the translation part exactly, and the variational formula over subgroups
of the dihedral group for the attack exponents at every rate (round note §189; computation by lane A).

Runtime: about 10 s.  Pure Python.

Claims.
(1) [P]+[T] Translation part (round note §187(a), (b)(i)-(ii); for M <= k, M | t iff M | a, so a' = a/M and k' = k/M):
    Lambda_trans(N, a; rho) = max over M = 2^j <= k of max([a <= M] C(N/M, (1 - rho)N/M - 1), [a <= 2M] f2(N/M, (1 - rho)N/M - 2)),
    f2(N', t') = number of sign vectors over the diameters of mu_{N'} (0, +, -) with a size-t' completion in the class, the distinct
    challenges of the binomial line at agreement margin 2.  Exact: f2(16, 6) = f2(16, 10) = 449, f2(32, 14) = 5 992 353,
    f2(32, 22) = f2(32, 10) = 1 352 097 (the last equal to the certificate engine's Lambda(32, k = 8, 2), lane A).
(2) [D] Variational formula: h(a, rho) = max over the families F1 (translation, a' = 1), F2 (translation, a' = 2 with its class),
    R (reflection pairs), K (Klein, mixed), E (Klein, even, one class) pulled back by M = 2^j, of h_family(rho)/M subject to
    a <= (base margin)·M; c(a, rho) = 2a h(a, rho).  At rate 1/2 it reproduces the exponent table of §177:
    c(1..8) = 2.00, 3.17, 3.48, 3.17, 3.96, 3.48, 2.77, 3.17.
(3) [D] Frontier at the allowance 2^{b - lambda}, b = 254.857, lambda = 128 (BLS12-381; instance numbers): the entry (N*, a) with the
    smallest attacked radius delta = 1 - rho - a/N* is (256, 3), 0.48828 at rate 1/2; (512, 5), 0.74023 at 1/4; (256, 2), 0.86719 at 1/8 (tied with (1024, 8));
    (1024, 5), 0.93262 at 1/16.  Completeness over all subgroups is Conjecture A; these are lower-bound (attack) predictions.

The prize is not proved.
"""
import sys, math, random, subprocess, os
from math import comb, log2
def f2(N, t):
    """distinct challenges of the binomial line at margin 2 (two-term M=1): eps-vectors over diameters with a size-t completion in the class."""
    H = N // 2
    def sums_b(Z, b):
        S = [set() for _ in range(b + 1)]; S[0].add(0)
        for d in Z:
            for k in range(min(b, len(Z)) - 1, -1, -1):
                if S[k]: S[k + 1] |= {(x + d) % H for x in S[k]}
        return S[b]
    best = 0
    for c in (0, H):
        tot = 0
        for mask in range(1 << H):
            Z = [m for m in range(H) if mask >> m & 1]; s = H - len(Z); b = t - s
            if b < 0 or b % 2 or b // 2 > len(Z): continue
            b //= 2; Sb = sums_b(Z, b); base = sum(m for m in range(H) if m not in Z) % N
            ach = {(b * H + 2 * x) % N for x in Sb}
            if s == 0: tot += 1 if (c - base) % N in ach else 0
            else: tot += sum(2 ** (s - 1) for par in (0, 1) if (c - base - par * H) % N in ach)
        best = max(best, tot)
    return best
H2 = lambda p: 0.0 if p <= 0 or p >= 1 else -(p * log2(p) + (1 - p) * log2(1 - p))
def h_eps(rho):            # per point, eps-alphabet on diameters: max H(q)/2 s.t. q0 >= |1 - 2 rho|
    q0 = max(1 / 3, abs(1 - 2 * rho)); return (H2(q0) + (1 - q0)) / 2
def h_saddle(P, beta, size):   # (1/size) log2 min_y P(y)/y^beta  (max entropy with mean size beta)
    f = lambda y: sum(c * y ** d for d, c in enumerate(P)) / y ** beta
    lo, hi = math.log(1e-9), math.log(1e9)
    for _ in range(300):
        m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
        if f(math.exp(m1)) < f(math.exp(m2)): hi = m2
        else: lo = m1
    return log2(f(math.exp((lo + hi) / 2))) / size
def families(rho):
    # (name, base margin, h per point at base); pull-back by M: margin M*base, h/M
    return [("F1 translation a'=1", 1, H2(rho)),
            ("F2 translation a'=2", 2, h_eps(rho)),
            ("R reflection pairs", 3, H2(rho) / 2),
            ("K Klein mixed", 3, h_saddle([1, 0, 3, 0, 1], 4 * (1 - rho), 4)),
            ("E even (one class)", 5, h_saddle([1, 0, 1, 0, 1], 4 * (1 - rho), 4))]
def h_of(a, rho):
    best = (0, None)
    for name, b, h in families(rho):
        M = 1
        while M <= 64:
            if a <= b * M and h / M > best[0]: best = (h / M, "%s x M=%d" % (name, M))
            M *= 2
    return best


def main():
    vals = (f2(16, 6), f2(16, 10), f2(32, 14), f2(32, 10))
    assert vals == (449, 449, 5992353, 1352097), vals
    print("(1) f2(16,6), f2(16,10), f2(32,14), f2(32,22) =", vals)
    B = 254.857 - 128
    expect_c = [2.00, 3.17, 3.48, 3.17, 3.96, 3.48, 2.77, 3.17]
    expect_front = {0.5: (3, 256, 0.48828), 0.25: (5, 512, 0.74023), 0.125: (2, 256, 0.86719), 0.0625: (5, 1024, 0.93262)}
    for rho in (0.5, 0.25, 0.125, 0.0625):
        cs = []
        best = None
        for a in range(1, 9):
            h, who = h_of(a, rho)
            cs.append(round(2 * a * h, 2))
            N = 16
            while h * N < B:
                N *= 2
            d = 1 - rho - a / N
            if best is None or d < best[3] - 1e-12:
                best = (a, N, round(d, 5), d)
        if rho == 0.5:
            assert cs == expect_c, cs
        assert best[:3] == expect_front[rho], (rho, best)
        print("(2)-(3) rate %-6g c(1..8) = %s; frontier a=%d at N*=%d, delta=%.5f" % ((rho, cs) + best[:3]))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
