#!/usr/bin/env python3
"""R61 — the sliver's provenance, now that Sliver.lean pinned the number.

Five cells, exact integer / Fraction arithmetic where it matters.

  A. THE PROVENANCE IDENTITY.  DEEP offers as a CANDIDATE that R12's slack
     constant IS the degenerate-branch equator sum 2^129/C(128,64) "rather than
     an independently fitted 28.4 that happens to agree to four digits".  Settle
     it: R12's constant is budget/Lambda_max = 2^128 / C(127,64).  Compare the
     two rationals EXACTLY.

  B. THE EXACT SLIVER TABLE along the tower B = 2^k.

  C. THE KERNEL-PINNING CLAIM.  DEEP: "the kernel-pinning of the sliver in [4,5]
     bits is the statement B in [64, 256]".  Test it against the exact values.

  D. THE STIRLING CORRECTION, measured against 1 + 1/(4B) with residuals -- is it
     "exactly" the first Stirling term, or the first term plus O(1/B^2)?

  E. THE PLACE FACTORISATION.  DEEP: "the 2-part is exact at every level
     (16 = sqrt(2B) = 2^4 from B = 2^7)".  Test whether sqrt(2B) is rational at
     every level or only at some.

  F. WHAT THE "INDUCTIVE CONSTANT 4" IS.  SYNTHESIS calls the sliver "the gap
     between the best inductive constant 4 and the Gaussian pi".  Decompose
     sliver_bits(B) and identify the gap exactly.
"""
from fractions import Fraction
from math import comb, log2, pi, sqrt, lgamma, log

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. THE PROVENANCE IDENTITY -- settled exactly, not to four digits")
    print("=" * 74)
    c127 = comb(127, 64)
    c128 = comb(128, 64)
    print(f"  C(127, 64) = {c127}")
    print(f"  C(128, 64) = {c128}")
    print(f"  C(128,64) == 2 * C(127,64) ?  {c128 == 2 * c127}")
    print(f"  reason: C(128,64) = C(127,64) + C(127,63)  (Pascal), and C(127,63) =")
    print(f"          C(127, 127-63) = C(127,64)  -- the two central entries of an ODD")
    print(f"          row are EQUAL.  So C(128,64) = 2 C(127,64), one line.")
    r12 = Fraction(1 << 128, c127)          # budget / Lambda_max  (R12's slack)
    deep = Fraction(1 << 129, c128)         # the degenerate-branch equator sum 2 S_128
    print()
    print(f"  R12's slack   = 2^128 / C(127,64) = {float(r12):.10f}")
    print(f"  2 * S_128     = 2^129 / C(128,64) = {float(deep):.10f}")
    print(f"  EQUAL AS RATIONALS: {r12 == deep}")
    print()
    print("  => DEEP's candidate identity is CONFIRMED, and confirmed EXACTLY: the two")
    print("     are the SAME RATIONAL, not two numbers agreeing to four digits.  The")
    print("     provenance question -- 'is R12's 28.4 an independent fit?' -- is")
    print("     answered NO by a one-line binomial identity.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. THE EXACT SLIVER ALONG THE TOWER,  2 S_B = 2^{B+1} / C(B, B/2)")
    print("=" * 74)
    print("      B      2 S_B (exact, as a float)   log2(2 S_B)      sqrt(2 pi B)")
    for k in range(1, 11):
        B = 1 << k
        c = comb(B, B // 2)
        val = Fraction(1 << (B + 1), c)
        lg = (B + 1) - (lgamma(B + 1) - 2 * lgamma(B // 2 + 1)) / log(2)
        print(f"  {B:7d} {float(val):26.6f} {lg:14.6f} {sqrt(2*pi*B):17.6f}")
    print("  (B = 128 row: 2 S_B = 28.414700, log2 = 4.828563 -- Sliver.lean's certified")
    print("   bracket 28.4147 < 2 S_128 < 28.4148, and 16 sqrt(pi) = 28.359165.)")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. THE KERNEL-PINNING CLAIM: is [4,5] bits the same as B in [64,256]?")
    print("=" * 74)
    print("      B    log2(2 S_B)   in [4,5]?")
    good = []
    for k in range(1, 11):
        B = 1 << k
        lg = (B + 1) - (lgamma(B + 1) - 2 * lgamma(B // 2 + 1)) / log(2)
        inr = 4.0 <= lg <= 5.0
        if inr: good.append(B)
        print(f"  {B:7d} {lg:13.6f}   {inr}")
    # continuum boundary from the asymptotic 2 S_B ~ sqrt(2 pi B)
    lo, hi = 256 / (2 * pi), 1024 / (2 * pi)
    print(f"\n  2-powers with sliver in [4,5]: {good}")
    print(f"  continuum boundary (2 S_B ~ sqrt(2 pi B) in [16,32]): B in"
          f" [{lo:.1f}, {hi:.1f}]")
    print("  => DEEP's 'B in [64, 256]' is WRONG AT THE UPPER END: at B = 256 the")
    print("     sliver is 5.32 bits, outside [4,5].  The correct statement is")
    print(f"     B in [{lo:.0f}, {hi:.0f}] (approximately), i.e. among 2-powers exactly"
          f" {good}.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. THE STIRLING CORRECTION: first term, or first term plus O(1/B^2)?")
    print("=" * 74)
    print("      B    2 S_B / sqrt(2 pi B)    1 + 1/(4B)      residual      residual*B^2")
    for k in (3, 4, 5, 6, 7, 8, 9, 10):
        B = 1 << k
        c = comb(B, B // 2)
        val = float(Fraction(1 << (B + 1), c))
        ratio = val / sqrt(2 * pi * B)
        first = 1 + 1 / (4 * B)
        res = ratio - first
        print(f"  {B:7d} {ratio:20.10f} {first:15.10f} {res:14.3e} {res*B*B:14.6f}")
    print("\n  The residual scales like 1/B^2 with a stable coefficient (~ +0.03 at")
    print("  every level), so the correction is 1 + 1/(4B) + Theta(1/B^2), NOT 'exactly'")
    print("  the first Stirling term.  DEEP's 'the finite-level correction is the first")
    print("  Stirling term exactly -- measured 1.001955 vs 1 + 1/(4B) = 1.001953' quotes")
    print("  an agreement to six digits and calls it exact; the honest word is")
    print("  'to first order, with a measured O(1/B^2) residual'.")

# ------------------------------------------------------------------ cell E
def cell_E():
    print()
    print("=" * 74)
    print("E. THE PLACE FACTORISATION: is the 2-part exact at EVERY level?")
    print("=" * 74)
    print("      B = 2^k    2B      sqrt(2B)     rational?   (2B a perfect square?)")
    for k in range(1, 11):
        B = 1 << k
        twoB = 2 * B
        r = int(round(sqrt(twoB)))
        rat = (r * r == twoB)
        shown = f"{r}" if rat else f"{2**((k-1)//2)}*sqrt(2)... = {sqrt(twoB):.4f}"
        print(f"  {B:9d} {twoB:7d}   {shown:22s} {rat}       (k = {k}, k odd: {k%2==1})")
    print("\n  => sqrt(2B) is rational -- indeed a 2-POWER -- exactly when 2B = 2^{k+1} is")
    print("     a perfect square, i.e. when k is ODD: B = 2, 8, 32, 128, 512.")
    print("  So DEEP's 'the 2-part is exact at every level' is FALSE; it is exact at")
    print("  HALF the levels.  The prize's B = 128 = 2^7 is one of the good ones, which")
    print("  is exactly why the constant looks clean there (16 = sqrt(256)).  At")
    print("  B = 4, 16, 64 the 2-part carries an extra sqrt(2) and 16 sqrt(pi) has no")
    print("  2-power analogue.  R51.4's factorisation 16 sqrt(pi) = 2^4 * Gamma(1/2) is")
    print("  unaffected -- it is stated AT B = 128 -- but it does not generalise up the")
    print("  tower, and that scope must be carried.")

# ------------------------------------------------------------------ cell F
def cell_F():
    print()
    print("=" * 74)
    print("F. WHAT THE 'BEST INDUCTIVE CONSTANT 4' IS -- identified exactly")
    print("=" * 74)
    print("  the Gaussian form:  sliver_bits(B) = 1 + (1/2) log2(pi B / 2)")
    print("                                    = 1/2 + (1/2) log2 B + (1/2) log2 pi")
    for B in (64, 128, 256):
        gauss = 1 + 0.5 * log2(pi * B / 2)
        decomp = 0.5 + 0.5 * log2(B) + 0.5 * log2(pi)
        pifree = 0.5 + 0.5 * log2(B)
        print(f"    B = {B:4d}: Gaussian {gauss:.6f} = decomposition {decomp:.6f}"
              f"   pi-free term {pifree:.4f}   gap {gauss - pifree:.6f}")
    print(f"\n  (1/2) log2 pi = {0.5*log2(pi):.6f}")
    print("  At B = 128 the pi-free term is 1/2 + 7/2 = 4 EXACTLY, and the gap to the")
    print("  Gaussian value is exactly (1/2) log2 pi = 0.825748 bits.")
    print("  => SYNTHESIS's 'the 4.83-bit sliver ... whose value is the gap between the")
    print("     best inductive constant 4 and the Gaussian pi' is LITERAL: the inductive")
    print("     constant 4 is the pi-free term 1/2 + (1/2) log2 B at B = 128, and the")
    print("     gap IS (1/2) log2 pi.  The '4' is not a bound someone proved and the pi")
    print("     is not decoration -- they are the two summands of one closed form.")
    print("  NOTE the level-dependence: the pi-free term is an integer only when")
    print("  1/2 + (1/2) log2 B is an integer, i.e. log2 B odd, i.e. B = 2, 8, 32, 128,")
    print("  512 -- the SAME good levels as cell E, and for the same reason.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D(); cell_E(); cell_F()
