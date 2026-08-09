#!/usr/bin/env python3
"""The l^p ladder for Lambda_max at the prize's reduced instance (256, 129, 1).

open_problem.md calls the prize "the l-infinity mass of power-sum fibers".  The
l^p links make that literal:

    ||Lambda||_1 = C(s,m)              (total, exact)
    ||Lambda||_k^k = M_k = sum_sigma Lambda(sigma)^k   (the k-replica count)
    ||Lambda||_inf = Lambda_max        (the prize)

and Lambda_max <= M_k^{1/k} for EVERY k, decreasing to Lambda_max.  So there is
a smallest k whose moment bound already clears the budget eps*|F| = 2^128.
This script computes it exactly in characteristic zero, where the comb reduction
gives the whole fibre profile in closed form:

    for t odd, #{sigma with |T| = t} = C(128,t) 2^t,  and each such fibre has
    Lambda = C(128-t, (129-t)/2).

Everything is exact big-integer arithmetic; only the reported logs are floats.
CAVEAT stated in the note: mod p the profile can only gain collisions, so these
M_k are LOWER bounds on the true moments, hence the k* found here is the
best case for the method, not a proof.
"""

from math import comb, log2

S, M, BUDGET = 256, 129, 128          # subset size, and log2(eps*|F|)
H = S // 2                            # 128 antipodal pairs


def profile():
    """[(multiplicity of sigma, fibre size)] over odd t, exact."""
    out = []
    for t in range(1, M + 1, 2):
        if H - t < 0:
            break
        f = comb(H - t, (M - t) // 2)
        if f == 0:
            continue
        out.append((t, comb(H, t) * 2 ** t, f))
    return out


def main():
    prof = profile()
    tot = sum(mult * f for _, mult, f in prof)
    nsig = sum(mult for _, mult, _ in prof)
    print(f"reduced instance: s = {S}, m = {M}, one condition; "
          f"budget = 2^{BUDGET}")
    print(f"  sum_sigma Lambda            = C(256,129) = 2^{log2(tot):.2f}  "
          f"(check: {tot == comb(S, M)})")
    print(f"  #sigma with Lambda > 0      = (3^128 - 1)/2 = 2^{log2(nsig):.2f}  "
          f"(check: {nsig == (3 ** H - 1) // 2})")
    print(f"  Lambda_max = C(127,64)      = 2^{log2(prof[0][2]):.4f}")
    print()
    print("=" * 70)
    print("THE LADDER:  Lambda_max <= M_k^{1/k},  decreasing in k")
    print("=" * 70)
    print(f"{'k':>4} {'log2 M_k':>14} {'log2 M_k^(1/k)':>16} "
          f"{'vs 2^128':>10} {'dominant t':>11}  verdict")
    kstar = None
    for k in range(1, 41):
        terms = [(mult * f ** k, t) for t, mult, f in prof]
        Mk = sum(x for x, _ in terms)
        dom = max(terms)[1]
        lg = log2(Mk) / k
        v = "CLEARS" if lg <= BUDGET else "fails"
        if lg <= BUDGET and kstar is None:
            kstar = k
        if k <= 12 or k % 5 == 0 or k == kstar:
            print(f"{k:>4} {log2(Mk):>14.2f} {lg:>16.4f} "
                  f"{lg-BUDGET:>+10.4f} {dom:>11}  {v}")
    print()
    print(f"  => SMALLEST MOMENT THAT CLEARS THE BUDGET: k* = {kstar}")
    print()
    print("=" * 70)
    print("WHAT EACH RUNG COSTS, in the prize's own currency")
    print("=" * 70)
    for k in (2, 3, kstar, kstar + 1):
        terms = [(mult * f ** k, t) for t, mult, f in prof]
        Mk = sum(x for x, _ in terms)
        print(f"  k = {k:>2}: need M_{k} <= 2^{k*BUDGET}; char-0 value "
              f"2^{log2(Mk):.2f}; slack {k*BUDGET - log2(Mk):>+8.2f} bits")
    print()
    print("  (k = 2 is the Cauchy-Schwarz/PTE-census bound: Lambda_max <= sqrt(M_2).)")

    print()
    print("=" * 70)
    print("WHY THE LOW MOMENTS FAIL: the bulk, not the max, dominates")
    print("=" * 70)
    print(f"{'k':>4} {'dominant t':>11} {'that t share':>14} "
          f"{'t=1 share':>12}")
    for k in (1, 2, 3, 5, 10, 20, 40):
        terms = [(mult * f ** k, t) for t, mult, f in prof]
        Mk = sum(x for x, _ in terms)
        dom_val, dom_t = max(terms)
        t1 = [x for x, t in terms if t == 1][0]
        print(f"{k:>4} {dom_t:>11} {dom_val/Mk:>14.6f} {t1/Mk:>12.3e}")
    print()
    print("  The max (t = 1) only dominates the moment once k is large;")
    print("  below that, M_k is a statement about the BULK of the profile.")


if __name__ == "__main__":
    main()
