#!/usr/bin/env python3
"""Measurement on the ANGULAR axis: it is band restriction, and the crystal is its dark state.

FOLD.IS.CLASSICAL.INDIVISIBILITY.IS.METAPLECTIC established that the radial axis
(the fold) is classical and all quantum content is angular.  That relocated the
measurement question but did not answer it.  This is the answer, with one real law,
one reading, and one honest negative.

THE IDENTIFICATION.  The corpus's central object already IS a measurement.
CodeCrystal G R = <H, band : Finset (AddChar G R), admissible> with admissibility
band ∩ H-perp = empty, and the syndrome is the Fourier transform RESTRICTED TO THE
BAND.  That has all three parts of a measurement: a choice of what to look at (a
finite subset of the ANGULAR index set), a classical record (q field elements), and
a loss (q coefficients out of n, with the fibre as the residual ignorance).  It is
also the reading R128's B2 already banked -- "the quantum formalism is the effective
theory of a BUDGET-LIMITED PROBE of an exactly-determined object" -- made precise:
the probe is a band, and its budget is q.

PART 1 (check, not news).  Band restriction is a genuine PROJECTIVE measurement:
P = sum over the band of the character projectors satisfies P^2 = P = P*, with
rank exactly |band|.  So "collapse" is projection onto the band's span and the
post-measurement ignorance is the complementary span -- textbook, and exact here.

PART 2 (a reading of banked material).  THE CRYSTAL IS THE DARK STATE.  A crystal
is H-periodic, so its Fourier support lies in H-perp, and admissibility says
band ∩ H-perp is empty -- hence its syndrome is IDENTICALLY ZERO.  Verified for
single cosets and unions.  This is Vanishing.Ew_block_eq_zero read as a statement
about measurement: a band measurement returns nothing whatsoever about a crystal.
Combined with crystal_eq_stationary this gives a two-axis characterization:

    RADIAL : the crystal is the FIXED POINT       -- nothing happens to it
    ANGULAR: the crystal is the DARK STATE        -- nothing is learned about it

so the crystal is simultaneously dynamically inert and epistemically invisible.

PART 3 (THE LAW, and the one piece with real content).  MEASUREMENT RESOLUTION
HALVES PER FOLD.  B7 banked the intertwining sigma_{n/2}(fold c)_r = sigma_n(c)_{2r},
so to read row r after a fold you needed row 2r before it: the ODD rows become
inaccessible.  After k folds only rows divisible by 2^k remain, so a band of q rows
retains |band ∩ 2^k Z| ~ q/2^k of them and is EXHAUSTED after about log_2(q) folds.
Information about the initial state decays at exactly one bit per tick.
AT THE PRIZE this reproduces a banked number and gives it a measurement meaning.
With D = d0(q) = 2^13 the band's deepest mode is chi_{2^12}, so the band goes blind
at fold 13 -- exactly the depth at which a crystal mode (2^13 | r) first lives.
FOLDNETWORK.FILTRATION.THM's "the crystal sits exactly one tree level beyond the
band's reach, radical deficit exactly 1" is therefore the statement that THE CRYSTAL
BECOMES VISIBLE EXACTLY ONE FOLD AFTER THE BAND GOES BLIND.

PART 4 (THE HONEST NEGATIVE).  Is the kernel of the measurement bigger than the
crystal span -- i.e. are there dark states that are NOT crystals?  That question is
exactly harith / the prize, and at every parameter reachable here the answer is NO:
the dark set is crystal-only, in char 0 AND in char p (F_17, mu_16).  In char 0 that
is forced, being Crystal.lean's theorem that power-sum agreement implies coset union.
So the measurement reframing RESTATES the open problem rather than advancing it, and
this file does not claim otherwise: no gas witness is exhibited, and "the gap between
kernel and crystal span is the gas" is a conjecture, not a result.
"""

import itertools
import numpy as np


def dft(n):
    j = np.arange(n)
    return np.exp(2j * np.pi / n) ** np.outer(j, j)


def part1_projective():
    print("1. BAND RESTRICTION IS A PROJECTIVE MEASUREMENT  (P^2 = P = P*)")
    for n, band in [(16, (1, 2, 3)), (16, (1, 3, 5, 7)), (32, (1, 2, 3, 4, 5))]:
        F = dft(n) / np.sqrt(n)
        P = sum(np.outer(F[r].conj(), F[r]) for r in band)
        print(f"   n={n:3d} band={band}:  P^2=P {np.allclose(P@P, P)}"
              f"  P=P* {np.allclose(P, P.conj().T)}"
              f"  rank {round(np.trace(P).real)} = |band| {len(band)}")


def part2_crystal_is_dark():
    print("\n2. THE CRYSTAL IS THE DARK STATE: zero syndrome on the band")

    def syndrome(idx, n, band):
        return np.array([sum(np.exp(2j * np.pi * r * a / n) for a in idx) for r in band])

    for n, E, band in [(16, 4, (1, 2, 3)), (16, 8, tuple(range(1, 8))), (32, 8, (1, 2, 3))]:
        H = list(range(0, n, n // E))
        Hperp = [r for r in range(n) if all((r * h) % n == 0 for h in H)]
        for name, idx in [("1 coset", H), ("2 cosets", H + [(h + 1) % n for h in H])]:
            s = syndrome(idx, n, band)
            print(f"   n={n:3d} E={E} {name:9s}: max|syndrome| = {np.abs(s).max():.1e}"
                  f"   dark: {np.allclose(s, 0)}"
                  f"   band∩H⊥ empty: {not set(band) & set(Hperp)}")


def part3_resolution_decay():
    print("\n3. THE LAW: MEASUREMENT RESOLUTION HALVES PER FOLD")
    print("   after k folds only rows divisible by 2^k survive (B7's intertwining)")
    for n, q in [(1024, 64), (1024, 256), (2 ** 20, 2 ** 12)]:
        band = set(range(1, q + 1))
        surv = [len({r for r in band if r % 2 ** k == 0}) for k in range(9)]
        blind = next(k for k in range(64) if not {r for r in band if r % 2 ** k == 0})
        print(f"   n=2^{n.bit_length()-1:<2d} |band|={q:<7d} surviving k=0..8 {surv}"
              f"   blind at k={blind}")
    print("   at the prize: band's deepest mode is chi_{2^12}, so the band goes blind at")
    print("   fold 13 -- exactly where a crystal mode (2^13 | r) first lives. That is")
    print("   FOLDNETWORK.FILTRATION.THM's 'radical deficit exactly 1', now with a")
    print("   measurement meaning: the crystal becomes visible one fold after the band dies.")


def part4_no_gas():
    print("\n4. HONEST NEGATIVE: no dark state that is not a crystal, at reachable parameters")
    n, p = 16, 17
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, k, p) != 1 for k in range(1, n)))
    mu = [pow(g, j, p) for j in range(n)]

    def syn_p(idx, q):
        return tuple(sum(pow(mu[a], r, p) for a in idx) % p for r in range(1, q + 1))

    def is_coset_union(c):
        cs = set(c)
        for k in range(1, 5):
            E = 2 ** k
            H = set(range(0, n, n // E))
            if len(c) % E == 0 and all({(a + h) % n for h in H} <= cs for a in c):
                return True
        return False

    print(f"   char p:  F_{p}, mu_{n} = <{g}>")
    print(f"   {'q':>3} {'t':>3} {'dark':>6} {'crystal':>8} {'GAS':>5}")
    for q in (3, 5):
        for t in (4, 6, 8):
            dark = [c for c in itertools.combinations(range(n), t) if syn_p(c, q) == (0,) * q]
            crys = [c for c in dark if is_coset_union(c)]
            print(f"   {q:>3} {t:>3} {len(dark):>6} {len(crys):>8} {len(dark)-len(crys):>5}")
    print("   => crystal-only everywhere reachable. In char 0 this is FORCED (Crystal.lean:")
    print("      power-sum agreement implies coset union). So the measurement reframing")
    print("      RESTATES harith; it does not advance it, and no gas witness is claimed.")


def part5_what_the_remaining_folds_do():
    """The follow-up this file registered: the band dies at fold ~log2(q) but the
    tower runs to v. What happens in the remaining folds?

    ANSWER: they are the B-LEG of the (D,B) factorization, and they DISSIPATE THE
    CRYSTAL. Not slack, and not empty of dynamics -- empty of MEASURABLE dynamics.
    """
    print("\n5. WHAT THE POST-BLINDNESS FOLDS DO: they are the B-leg, and they erase")
    hdr = (f"   {'v':>3} {'q':>6} {'log2D':>6} {'log2B':>6} {'blind at':>9}"
           f" {'crystal modes':>14} {'B':>6} {'folds left':>11}")
    print(hdr)
    for v, q in [(6, 12), (8, 50), (10, 200), (20, 4096)]:
        n = 2 ** v
        D = 1
        while D <= q:
            D *= 2
        B = n // D
        band = set(range(1, q + 1))
        blind = next(k for k in range(64) if not {r for r in band if r % 2 ** k == 0})
        cmodes = len([r for r in range(n) if r % D == 0])
        assert blind == D.bit_length() - 1 and cmodes == B      # the two exact facts
        print(f"   {v:>3} {q:>6} {D.bit_length()-1:>6} {B.bit_length()-1:>6} {blind:>9}"
              f" {cmodes:>14} {B:>6} {v-blind:>11}")
    print("   band blind at fold log2(D) EXACTLY; crystal modes = B EXACTLY; and")
    print("   log2(D) + log2(B) = v, which is D*B = n. So the tower splits at the band's")
    print("   death and THE SPLIT IS THE (D,B) FACTORIZATION -- the 7 folds are the B-leg.")
    print()
    print("   crystal mode count past its own depth (DepthSector k = {r : 2^k | r}):")
    for v, q in [(6, 12), (20, 4096)]:
        n = 2 ** v
        D = 1
        while D <= q:
            D *= 2
        L = D.bit_length() - 1
        print(f"     v={v:2d} D=2^{L}: depths {L}..{v} -> "
              f"{[len([r for r in range(n) if r % 2**k == 0]) for k in range(L, v+1)]}")
    print("   halves every fold, B -> 1. And univ/Completeness.l2Sq_pullback says depth k")
    print("   gives EXACTLY k lossless folds -- so past its own depth the crystal is NOT")
    print("   protected. The image of a union of j cosets of mu_D under the D-power map is")
    print("   an arbitrary j-subset of mu_B: the block structure is entirely consumed by the")
    print("   first log2(D) folds, and what remains is generic.")
    print()
    print("   AT THE PRIZE (v=20, q~2^12, D=2^13, B=2^7):")
    print("     folds  1..12 : band SEES,  crystal PROTECTED")
    print("     fold      13 : band DEAD,  crystal PROTECTED   <- one fold of grace")
    print("     folds 14..20 : band DEAD,  crystal DISSIPATING  (the 7)")
    print("   'radical deficit exactly 1' IS that one fold of grace.")
    print("   DEFLATION: 7 = log2(B) = v - log2(d0(q)), so it is fixed by the PRIZE's q.")
    print("   'Why 7' reduces to 'why q ~ 2^12', a parameter choice, not a fact about the")
    print("   model. The number carries no independent significance.")


if __name__ == "__main__":
    part1_projective()
    part2_crystal_is_dark()
    part3_resolution_decay()
    part4_no_gas()
    part5_what_the_remaining_folds_do()
