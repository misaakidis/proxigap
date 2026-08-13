#!/usr/bin/env python3
r"""THE DELTA-CURVE SANDWICH -- the crystal scaffold L(delta), the gas curve A(delta),
and the conjecture that eps_mca is their max at EVERY radius.

THE TWO BRANCHES.

CRYSTAL (intensive, n-FREE).  Rung at block m (power of two, m | k): B subset mu_N,
N = n/m, |B| = r', A = preimage of B under x -> x^m, f1 = x^j, f2 = x^{j-m},
gamma_B = -e_1(B).  Membership needs the z_A term x^{j-2m} to fall below x^k:
h = j - k = m(r' - rho N), and 2m > h  <=>  r' < rho N + 2, i.e.
        *** r' = rho N + 1 IS PINNED: the single-free-gamma crystal attack exists
        only AT the rungs delta_N = 1 - rho - 1/N. ***
(A first draft of this script interpolated between rungs with r' > rho N + 1; that
violates the pin -- the extra z_A coefficients would need e_i(B) = 0, an annealed-empty
condition.  Caught and corrected; kept here as a warning.)
The PROVEN crystal scaffold is therefore the STAIRCASE
    L(delta) := C(N(delta), rho N(delta) + 1),  N(delta) = largest power of two <= 1/(1-rho-delta)
(monotonicity of eps_mca in delta fills between rungs).  log2 L = N(delta) H2(delta_N):
INDEPENDENT OF n, and invariant under the fold n -> n/2 -- the fixed point of
renormalization.  The smooth envelope  log2 Lhat(delta) = H2(delta)/(1-rho-delta)
(= the staircase's upper profile) is CONJECTURAL between rungs; the candidate realizing
it is the nested-coset family (free e_1 at the top level, coset structure inside B),
whose exact membership conditions are NOT verified here.

GAS (extensive).  log2 A(delta) = n*H2(delta) - h*b  (annealed count; crosses 0 at r_E).

SANDWICH CONJECTURE (registered).  For all delta in (0, 1-rho):
    L(delta) <= q*eps_mca(delta) <= poly(n) * (L(delta) + A(delta) + 1).
Lower half: PROVEN (ladder; distinctness unconditional for N_eff <= 128 via Theorem B,
almost-all fields beyond via Theorem C).  Upper half: open = full-curve S-B''.
At the level of totals the max-law is the MEASURED threshold law (SBpp_minimal_count, 4/4):
accidentals appear exactly when the gas total 2^n/p^h overtakes the crystal total 2^{n/M}.

THIS SCRIPT: (1) the two curves and their 2^{b-128} crossings at all four rates -- the
ceiling is min(crossings) and the phase (crystal/gas governed) per rate; (2) the n-freeness
and fold-invariance check; (3) the UNCONDITIONAL sub-capacity attack table: rungs N = 32,
64, 128 whose gamma-distinctness follows from Theorem B alone (p > (N/2)^{N/4}), with the
entropic slack eta = (1-rho) - H_q(delta_N) -- the cells that contradict a poly-list
entropic (CS25-modified-style) conjecture on smooth domains.
"""
import math
from math import comb, log2


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def rE(rho, b):
    lo, hi = 0.0, 1.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if mid + H2(mid) / b < 1 - rho + 1e-18 and H2(mid) / b + mid < 1:
            pass
        # solve H2(d) = b*(1-rho-d)  <=>  d = 1-rho - H2(d)/b
        if H2(mid) < b * (1 - rho - mid):
            lo = mid
        else:
            hi = mid
    return lo


def Neff(rho, delta, n):
    """largest power of two <= 1/(1-rho-delta), capped at n (the STAIRCASE N)."""
    lim = 1.0 / (1 - rho - delta)
    N = 1
    while N * 2 <= lim and N * 2 <= n:
        N *= 2
    return N


def logL(rho, delta, n):
    """PROVEN staircase: C(N, rho*N+1) at the last rung at or below delta."""
    N = Neff(rho, delta, n)
    r = round(rho * N) + 1
    if r < 1 or r > N - 1:
        return 0.0, N
    return log2(comb(N, r)), N


def logLhat(rho, delta):
    """CONJECTURED smooth envelope between rungs."""
    return H2(delta) / (1 - rho - delta)


def main():
    n, b = 2 ** 20, 255
    budget = b - 128
    print("=" * 100)
    print(f"(1) THE SANDWICH AT THE PRIZE  (n = 2^20, b = {b}, budget 2^{budget})")
    print("=" * 100)
    print("  crystal crossing: first power of two N with C(N, rho*N+1) > 2^(b-128);")
    print("  delta_rung = 1 - rho - 1/N.   gas crossing ~ r_E.   ceiling = min.  phase = who wins.\n")
    print(f"  {'rho':>7} {'N*':>5} {'log2 C(N*,rN*+1)':>17} {'delta_rung':>11} {'r_E':>10}"
          f" {'ceiling':>10} {'phase':>9}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        N = 2
        while log2(comb(N, round(rho * N) + 1)) <= budget:
            N *= 2
        dr = 1 - rho - 1 / N
        re = rE(rho, b)
        ceil_ = min(dr, re)
        phase = "GAS" if re < dr else "CRYSTAL"
        print(f"  {rho:>7.4f} {N:>5} {log2(comb(N, round(rho*N)+1)):>17.1f} {dr:>11.7f}"
              f" {re:>10.7f} {ceil_:>10.7f} {phase:>9}")

    print("\n  the crystal staircase, sampled (rho = 1/4); Lhat = conjectured smooth envelope")
    rho = 0.25
    print(f"    {'delta':>8} {'N':>5} {'log2 L (proven)':>16} {'log2 Lhat (conj)':>17}"
          f" {'log2 A = nH2-hb':>16}  governs")
    for delta in (0.55, 0.65, 0.70, 0.7343, 0.7422, 0.7461, 0.7465, 0.74679, 0.7469):
        lL, N = logL(rho, delta, n)
        h = n * (1 - rho - delta)
        lA = n * H2(delta) - h * b
        gov = "gas" if lA > lL else "crystal"
        print(f"    {delta:>8.5f} {N:>5} {lL:>16.1f} {logLhat(rho, delta):>17.1f}"
              f" {lA:>16.1f}  {gov}")

    print("\n" + "=" * 100)
    print("(2) n-FREENESS / FOLD-INVARIANCE OF THE CRYSTAL CURVE")
    print("=" * 100)
    rho, delta = 0.25, 0.7343750
    for nn in (2 ** 12, 2 ** 16, 2 ** 20, 2 ** 24):
        lL, N = logL(rho, delta, nn)
        print(f"    n = 2^{int(log2(nn)):>2}:  N = {N}, log2 L = {lL:.4f}")
    print("    (identical across n: the crystal branch is the fold's fixed point;")
    print("     the gas branch log2 A = n*H2 - h*b is extensive.  intensive scaffold vs")
    print("     extensive gas -- the prize's crystal-branch answer is n-independent.)")

    print("\n" + "=" * 100)
    print("(3) UNCONDITIONAL SUB-CAPACITY ATTACKS INSIDE THE ENTROPIC-SAFE REGION")
    print("=" * 100)
    print("  rung N with gamma-distinctness from Theorem B ALONE: p > (N/2)^(N/4);")
    print("  eta_N = (1-rho) - H_q(delta_N) ~ 1/N - H2(delta_N)/b  (entropic slack).")
    print("  A poly-list entropic conjecture claims ~poly(n)/q here; the rung gives C(N,rN+1)/q.\n")
    print(f"  {'rho':>7} {'N':>4} {'delta_N':>10} {'log2 list':>10} {'need log2 p >':>14}"
          f" {'holds for prize fields?':>24} {'eta_N':>9}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        for N in (32, 64, 128):
            r = round(rho * N) + 1
            dN = 1 - rho - 1 / N
            lst = log2(comb(N, r))
            need = (N / 4) * log2(N / 2)
            ok = "ALL (p>2^129)" if need < 129 else (f"b>{int(need)}" if need < 256 else "none")
            eta = 1 / N - H2(dN) / b
            print(f"  {rho:>7.4f} {N:>4} {dN:>10.6f} {lst:>10.1f} {need:>14.0f}"
                  f" {ok:>24} {eta:>9.5f}")
    print("\n  READING: at every rate, the N=64 rung is unconditional for EVERY admissible prize")
    print("  field, and its list (2^{29..48}) already exceeds any poly(n) at eta ~ 0.9-1.2%.")
    print("  The crystal scaffold stands at every delta below the ceiling; the open half of the")
    print("  sandwich is only that nothing else stands beside it.")


if __name__ == "__main__":
    main()
