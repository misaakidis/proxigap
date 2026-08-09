#!/usr/bin/env python3
"""The dyadic coset staircase, and where it crosses the prize budget.

For a smooth domain L = mu_n (n = 2^t, forced by [ABF26] Def 2.12) and rate rho,
the coset construction at index u | n is:

    H = mu_{n/u},  labels mu_u,  S subset mu_u with |S| = rho*u + 1,
    W monic of Y-degree |S|,  f_S = W - prod_{a in S}(Y - a),  Y = X^{n/u}.

f_S agrees with W on (n/u)|S| points and is a codeword iff sum_{a in S} a is the
constant fixed by W.  So

    radius   delta_u = 1 - rho - 1/u
    count    Lambda_u = C(u/2 - 1, rho*u/2)      (exact char-0 max, comb reduction)

This script computes the staircase exactly (big integers, no Stirling), locates
the continuum crossing of the budget eps* |F|, and reports the last rung below it
for each prize rate.  Everything is derived here; nothing is carried.
"""

from math import comb, log2, pi, log

L_BITS = 256          # log2 |F|
B_BITS = 128          # log2 (1/eps*)
BUDGET_BITS = L_BITS - B_BITS      # log2 (eps* |F|)
N_BITS = 20           # log2 n for the prize instance
N = 1 << N_BITS


def lam(u, rho_num, rho_den):
    """Exact char-0 maximum fibre of the index-u coset family at rate rho."""
    m = u * rho_num // rho_den            # rho*u
    if u * rho_num % rho_den:
        return None                        # rho*u not an integer
    if m % 2:
        return None                        # need rho*u even for t = 1
    return comb(u // 2 - 1, m // 2)


def report(rho_num, rho_den, label):
    print(f"\n=== rate rho = {rho_num}/{rho_den} ===")
    print(f"{'u':>6} {'delta_u':>14} {'j_u (n=2^20)':>14} {'log2 Lambda_u':>14} "
          f"{'vs budget':>12}  verdict")
    last_ok, first_bad = None, None
    for v in range(4, 14):
        u = 1 << v
        c = lam(u, rho_num, rho_den)
        if c is None or c == 0:
            continue
        lg = log2(c)
        delta = 1 - rho_num / rho_den - 1 / u
        j = N - (N // u) * (u * rho_num // rho_den + 1)
        verdict = "REFUTES" if lg > BUDGET_BITS else "under budget"
        if lg > BUDGET_BITS:
            if first_bad is None:
                first_bad = (u, delta, j, lg)
        else:
            last_ok = (u, delta, j, lg)
        print(f"{u:>6} {delta:>14.9f} {j:>14} {lg:>14.2f} "
              f"{lg - BUDGET_BITS:>+12.2f}  {verdict}")

    # continuum crossing: smallest even u with C(u/2-1, rho*u/2) > 2^BUDGET
    uc = None
    for u in range(4, 4000, 2):
        c = lam(u, rho_num, rho_den)
        if c is None:
            continue
        if log2(c) > BUDGET_BITS:
            uc = u
            break
    print(f"  continuum crossing (smallest even u that refutes): u_c = {uc}")
    if last_ok and first_bad:
        print(f"  last rung under budget : u = {last_ok[0]}, delta = {last_ok[1]:.9f}, "
              f"short by {BUDGET_BITS - last_ok[3]:.2f} bits")
        print(f"  first rung that refutes: u = {first_bad[0]}, delta = {first_bad[1]:.9f}, "
              f"over by {first_bad[3] - BUDGET_BITS:.2f} bits")
        print(f"  ==> predicted delta* = 1 - rho - 1/{last_ok[0]} = {last_ok[1]:.9f}"
              f"   (grid j = {last_ok[2]})")
        print(f"  ==> proved ceiling delta* < {first_bad[1]:.9f} (grid j = {first_bad[2]})")
        print(f"  ==> open window: {first_bad[2] - last_ok[2]} grid points")


def stirling_check():
    print("\n=== the shortfall is exactly the Stirling defect ===")
    for u in (256, 512):
        c = comb(u // 2 - 1, u // 4)
        exact = log2(c)
        # C(2M-1, M) = C(2M,M)/2 ~ 4^M / (2 sqrt(pi M)),  M = u/4
        M = u // 4
        approx = 2 * M - 1 - 0.5 * log2(pi * M)
        print(f"  u = {u:>4}: exact {exact:.4f}   Stirling {approx:.4f}   "
              f"diff {exact - approx:+.4f}")
    u = 256
    print(f"  budget {BUDGET_BITS} - log2 C(127,64) = "
          f"{BUDGET_BITS - log2(comb(127, 64)):.4f} bits")
    print(f"  predicted shortfall 1 + (1/2)log2(64 pi) = "
          f"{1 + 0.5 * log2(64 * pi):.4f} bits")


def why_256():
    print("\n=== why the crossing lands where it does ===")
    # log2 C(u/2-1, u/4) ~ u/2 - 1 - (1/2)log2(pi u /4)
    # crossing: u/2 - 1 - (1/2)log2(pi u/4) = L - B  =>  u ~ 2(L-B) + 2 + log2(pi u/4)
    LmB = BUDGET_BITS
    u = 2 * LmB
    for _ in range(50):
        u = 2 * LmB + 2 + log2(pi * u / 4)
    print(f"  continuum solution of  u/2 - 1 - (1/2)log2(pi u/4) = L - B :  u_c = {u:.2f}")
    print(f"  leading term 2(L - B) = 2({L_BITS} - {B_BITS}) = {2*(L_BITS-B_BITS)}")
    print(f"  the prize sets B = L/2, so 2(L - B) = L = {L_BITS} = log2|F| exactly;")
    print(f"  L is itself a power of two, so floor_2(u_c) = {1 << int(log2(u))} = L.")
    print(f"  hence  1/2 - delta* = 1/L = 1/log2|F|  -- the banked identity, derived.")
    print(f"  the factor 2 in 2(L-B) is the antipodal pairing: u labels, u/2 free pairs.")


if __name__ == "__main__":
    print(f"budget: eps*|F| = 2^{BUDGET_BITS};  n = 2^{N_BITS};  smooth domain forces u = 2^v")
    stirling_check()
    why_256()
    for num, den, lab in ((1, 2, "prize rate"), (1, 4, ""), (1, 8, ""), (1, 16, "")):
        report(num, den, lab)
