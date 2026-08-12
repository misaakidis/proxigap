#!/usr/bin/env python3
r"""IS ACC.PHASE's "GAS" A BOLTZMANN GAS?  Read the break condition as thermodynamics.

ACC.PHASE's gas condition, verbatim: break when  b*log2|B| <~ n H_2(delta) - 128,
with agreement gap b = n(1 - rho - delta).  Rearranged:

        n H_2(delta)   -   b * log2 p   >~   128
        \__________/       \_________/
          ENTROPY S          ENERGY E * beta        beta = log2 p  (bits per coincidence)

So the gas branch is EXACTLY a free energy  F = E - T S  with

        energy   E = b          (one unit per forced agreement coordinate)
        entropy  S = n H_2(delta)   (positional entropy of the error support)
        inverse temperature  beta = 1/T = log2 p   bits per unit energy.

That is a Boltzmann gap-gas in the sense of Wolf's prime gas -- same shape, but Wolf's
prime gas has beta = 1/log N (energy = prime gap, HOT) while ours has beta = log2 p
(energy = agreement gap, COLD: 252 bits per unit).  THIS SCRIPT TESTS THREE CLAIMS.

C1.  b_gas = (n H_2(delta) - 128)/log2 p exactly reproduces ACC.PHASE's banked 4157.
C2.  b_crystal = n/u* with u* = 256 reproduces the banked 4096.
C3.  Hence GAS BINDS iff b_gas > b_crystal iff  H_2(delta) > log2(p)/u* + 128/n,
     so THE PHASE BOUNDARY IS log2 p = u* (up to the 128/n and H_2 corrections),
     i.e. the field element is exactly as wide as the comb's period.
     ACC.PHASE's note prints this threshold as "H_2 > u* log2(p)/n = 0.985" -- CHECK
     WHETHER THAT EXPRESSION EVALUATES TO 0.985 OR WHETHER IT IS log2(p)/u*.
"""
from math import log2


def H2(x):
    return -x * log2(x) - (1 - x) * log2(1 - x)


def main():
    n, rho, USTAR, SEC = 1 << 20, 0.5, 256, 128
    print(f"n = 2^20 = {n}, rho = {rho}, u* = {USTAR}, security = {SEC} bits\n")

    print("C1/C2: the two break gaps, as functions of log2 p")
    print(f"  {'log2 p':>9} {'delta_gas':>11} {'b_gas':>8} {'b_crystal':>10} {'binds':>8}")
    for lp in [251.17, 252.15, 254.0, 255.0, 255.955, 256.0, 260.0]:
        # solve b_gas = (n H_2(delta) - SEC)/lp with delta = 1 - rho - b/n, by iteration
        b = n / lp
        for _ in range(200):
            delta = 1 - rho - b / n
            b = (n * H2(delta) - SEC) / lp
        b_c = n / USTAR
        print(f"  {lp:>9.3f} {1-rho-b/n:>11.6f} {b:>8.1f} {b_c:>10.1f} "
              f"{'GAS' if b > b_c else 'CRYSTAL':>8}")

    print("\n  BANKED (ACC.PHASE): gas gap 4157 at log2 p = 252.15, crystal gap 4096,")
    print("  rho = 1/2 is GAS, phase boundary at 2^255.955.")

    print("\nC3: the threshold, and an audit of the printed expression")
    lp = 252.15
    b = n / lp
    for _ in range(200):
        b = (n * H2(1 - rho - b / n) - SEC) / lp
    delta = 1 - rho - b / n
    print(f"  H_2(delta) at the gas break            = {H2(delta):.6f}")
    print(f"  log2(p)/u* + 128/n   [my derivation]   = {lp/USTAR + SEC/n:.6f}")
    print(f"  u* * log2(p)/n       [as PRINTED]      = {USTAR*lp/n:.6f}   <-- ?")
    print(f"  gas binds? H_2 > log2(p)/u* + 128/n : "
          f"{H2(delta) > lp/USTAR + SEC/n}")

    print("\n  exact boundary: solve H_2(delta) = log2(p)/u* + 128/n for log2 p")
    lo, hi = 200.0, 300.0
    for _ in range(200):
        mid = (lo + hi) / 2
        b = n / mid
        for _ in range(300):
            b = (n * H2(1 - rho - b / n) - SEC) / mid
        if b > n / USTAR:
            lo = mid
        else:
            hi = mid
    print(f"    log2 p* = {lo:.3f}   (banked: 255.955;  naive u* = {USTAR})")

    print("\nTEMPERATURE, both gases, in the same units (energy = an integer gap,")
    print("so kT is dimensionless and the two ARE comparable):")
    print(f"  Wolf  (energy = prime gap d)     kT = ln N   -> {lp*0.693:.1f} at N = p")
    print(f"  ours  (energy = agreement gap b) kT = 1/ln q -> {1/(lp*0.693):.5f}")
    print("  CHOICE-FREE FORM: Wolf's kT = ln N > 1 for every N > e;")
    print("                    ours   kT = 1/ln q < 1 for every q > e.")
    print("  The two gases sit on OPPOSITE SIDES OF UNIT TEMPERATURE, always.")

    print("\n=== OUR PARTITION FUNCTION, EXACTLY ===")
    print("  Z = Vol_q(r,n)/q^r = sum_b C(n,r-b) q^-b (1-1/q)^{r-b}")
    print("  degeneracy g(b) = C(n,r-b), Boltzmann weight q^-b, beta = log2 q.")
    print("  Ground state b = 0 is the CAPACITY radius.  THERE ARE TWO DISTINCT")
    print("  EXCITATIONS AND THEY HAVE DIFFERENT PRICES -- do not conflate them:")
    print("    ZERO-MODE  : put a zero at one of the r support sites.")
    print("                 E = log2 q, S = log2 r  ->  F_zero = log2 q - log2 r.")
    print("                 This is the r/q in ACC.COSETID's squeeze.")
    print("    RADIAL     : b -> b+1, shrink the radius by one grid point.")
    print("                 E = log2 q, S = log2[C(n,r-b-1)/C(n,r-b)] ~ 0 at rho=1/2")
    print("                 because C(n,j) is FLAT at its maximum j = n/2.")
    print("                 ->  F_radial = log2 q, UNSUBSIDISED.")
    print(f"  {'n':>9} {'log2 q':>7} {'F_zero':>9} {'F_radial':>10} "
          f"{'exact -log2(Z/g0 - 1)':>22}")
    for nn, kk in [(64, 32), (1024, 512), (1 << 20, 1 << 19)]:
        rr = nn - kk
        for lqq in [64, 252]:
            qq = 1 << lqq
            from math import comb as C
            from fractions import Fraction
            f_zero, f_rad = lqq - log2(rr), lqq - log2(C(nn, rr - 1) / C(nn, rr))
            if nn <= 1024:
                Z = sum(Fraction(C(nn, j) * (qq - 1) ** j, qq ** rr)
                        for j in range(rr + 1))
                g0 = Fraction(C(nn, rr) * (qq - 1) ** rr, qq ** rr)
                ex = Z / g0 - 1
                exs = f"{log2(ex.denominator) - log2(ex.numerator):>22.3f}"
            else:
                exs = f"{'(too large)':>22}"
            print(f"  {nn:>9} {lqq:>7} {f_zero:>9.2f} {f_rad:>10.2f} {exs}")
    print("\n  -> the 'exact' column matches F_radial (252.044 at n=64: log2 q minus")
    print("     log2[C(n,r-1)/C(n,r)] = 252 - log2(32/33)), NOT F_zero.")
    print("  -> F_zero = 252 - 19 = 233 at the flagship, and THAT is the number in")
    print("     ACC.COSETID's squeeze 2^-233, in ACC.SQUEEZEWIDTH's one-grid-point")
    print("     bound 2^+233, and in the '252:19 exchange rate'.  The two prices are")
    print("     different objects: the squeeze is a ZERO-MODE statement, the")
    print("     partition-function ratio is a RADIAL one.")
    print("  -> AND THE REASON F_radial IS UNSUBSIDISED IS THE SAME REASON rho = 1/2")
    print("     IS ACC.PHASE's UNIQUE GAS RATE: C(n,j) is maximal and hence FLAT at")
    print("     j = n/2, so the radial move buys no positional entropy.  One cause.")


if __name__ == "__main__":
    main()
