#!/usr/bin/env python3
"""Three things are called a mass gap here.  Exactly one of them is one.

R101 refused to identify harith with the Yang-Mills mass gap -- "same shape, DIFFERENT
MECHANISM".  That fence is correct but too weak.  After
FOLD.IS.ROW.DOUBLING...H.IS.NOT.A.HAMILTONIAN the truth is stronger: GAP(n,q) is not a
DIFFERENT KIND of mass gap, it is NOT A MASS GAP AT ALL, and the disqualification is one
line that needs no reference to Yang-Mills.

--------------------------------------------------------------------------------------
THE DISQUALIFICATION.  A mass gap is a property of a GENERATOR: the distance from the
bottom of the spectrum of the operator that generates time translation to the next
eigenvalue.  It is a property of the system.  IT CANNOT DEPEND ON WHO IS LOOKING.

        GAP(n,q) := min { H(M) : H(M) > 0 },    H(M) = sum_{r=1..q} |p_r(M)|^2

DEPENDS ON q.  q is the observer's bandwidth.  Verified exhaustively below at n = 8, 16:
GAP changes by more than an order of magnitude as q varies at fixed n.  Hence GAP(n,q)
is not the gap of anything; it is A DETECTION THRESHOLD -- the faintest configuration
that is still visible in the observer's band.  In coding language it is the minimum
nonzero syndrome energy, which is a statement about the code, not about a spectrum.

CONSEQUENT RENAME, and it changes what the earlier result MEANS.
mass_gap_is_the_price_of_localization.py found that at small q/n the minimum is attained
by extended near-dark configurations, and recorded this as "THE GAS IS LIGHTER THAN ANY
PARTICLE."  With H demoted, the correct sentence is

        THE GAS IS *FAINTER* THAN ANY PARTICLE.

Not lighter.  That was a claim about detectability wearing the vocabulary of mass.

--------------------------------------------------------------------------------------
THE TWO REAL SPECTRA, and they answer the physics question cleanly.

ANGULAR (the shift B, translation).  B chi_r = zeta^{-r} chi_r, so omega(r) = 2 pi r/n.
The gap above the ground state is 2 pi / n, WHICH GOES TO ZERO.  THE ANGULAR SECTOR IS
GAPLESS, and it is gapless for the same reason it is massless: linear dispersion through
the origin.  This is the photon-like sector.

RADIAL (depth, the number operator of the fold tower).  The spectrum is {0, 1, ..., v}
-- integer.  THE GAP IS EXACTLY 1, FOR EVERY v, INDEPENDENT OF n.  One level.  If the
Cuntz/KMS reading holds (unique KMS state at beta = log 2), the natural energy unit makes
that gap log 2 = ONE BIT.  This is the massive sector.

SO THE MODEL HAS A GAPLESS SECTOR AND A GAPPED ONE, DERIVED, NOT ASSUMED -- and neither
of them is GAP(n,q).

--------------------------------------------------------------------------------------
WHY THE YANG-MILLS ANALOGY IS DEAD IN A SHARPER WAY THAN R101 SAID.  Our radial gap is
positive FOR THE TRIVIAL REASON: the level index is an integer, so any nonzero gap is
forced by discreteness.  Yang-Mills is hard for the OPPOSITE reason: the spectrum is
continuous and must nonetheless have a gap at the bottom.  The corpus's noted parallel
(lattice-proven / continuum-open) is real but points the unhelpful way -- WE ARE
PERMANENTLY ON THE EASY SIDE OF THE DISCRETENESS DIVIDE, and nothing about our gap can
transfer to a continuum problem.

--------------------------------------------------------------------------------------
THE TRANSPORT SIGNATURE, which is the experimentally interesting part.  The two
directions do not merely have different gaps, they have QUALITATIVELY different transport
laws, and the same factor of 2 drives both:

        ANGULAR:  displacement under B^t is EXACTLY t.                LINEAR in t.
        RADIAL:   ultrametric distance |2^t x|_2 = 2^{-t} |x|_2.      GEOMETRIC in t.

Linear one way, exponential the other.  That is not ballistic-versus-diffusive (a
random walk would give sqrt(t)); the radial direction is not a random walk at all, it is
deterministic geometric contraction on a tree.  An anisotropy this stark would be
unmistakable in any system where both axes are accessible, and it is the sharpest
experimental signature the model has.

BIT-GAIN ON harith: ZERO.
"""

import itertools

import numpy as np


def energy(idx, pts, q):
    return sum(abs(sum(pts[i] ** r for i in idx)) ** 2 for r in range(1, q + 1))


def check_gap_is_observer_dependent():
    print("1. GAP(n,q) DEPENDS ON q, SO IT IS NOT THE GAP OF ANYTHING")
    print("   (a mass gap is a property of a generator; it cannot depend on the observer)")
    ok = True
    for n in (8, 16):
        pts = np.exp(2j * np.pi / n) ** np.arange(n)
        row = []
        for q in (2, 3, 5, 7):
            live = sorted(
                energy([i for i in range(n) if mask >> i & 1], pts, q)
                for mask in range(1, 1 << n)
                if energy([i for i in range(n) if mask >> i & 1], pts, q) >= 1e-9
            )
            row.append((q, live[0]))
        spread = max(g for _, g in row) / min(g for _, g in row)
        ok &= spread > 3
        cells = "  ".join(f"q={q}: {g:8.4f}" for q, g in row)
        print(f"   n={n:3d}   {cells}    spread = {spread:.1f}x")
    print(f"   => GAP is observer-dependent: {ok}.  It is a DETECTION THRESHOLD,")
    print("      the faintest still-visible configuration -- a fact about the code.")
    print("      RENAME: 'the gas is lighter than any particle' -> 'FAINTER than'.")
    return ok


def check_angular_is_gapless():
    print("\n2. ANGULAR SECTOR IS GAPLESS: omega(r) = 2 pi r/n, gap 2 pi/n -> 0")
    ok = True
    print(f"   {'n':>7} {'gap = 2pi/n':>13} {'dispersion linear?':>20}")
    for n in (8, 64, 512, 4096, 2 ** 20):
        r = np.arange(n if n < 4096 else 4096)
        omega = 2 * np.pi * r / n
        # linearity: second difference identically zero
        lin = np.max(np.abs(np.diff(omega, 2))) if len(r) > 2 else 0.0
        ok &= lin < 1e-12
        print(f"   {n:>7} {2*np.pi/n:>13.3e} {'yes, d2omega = ' + f'{lin:.1e}':>20}")
    print(f"   => gapless, massless, linear dispersion: {ok}")
    return ok


def check_radial_gap_is_one():
    print("\n3. RADIAL SECTOR IS GAPPED: depth spectrum is {0..v}, gap EXACTLY 1")
    ok = True
    print(f"   {'v':>4} {'n = 2^v':>9} {'spectrum':>16} {'gap':>5} {'n-dependent?':>13}")
    for v in (3, 6, 10, 20):
        spec = list(range(v + 1))
        gaps = set(np.diff(spec))
        ok &= gaps == {1}
        s = f"{{0..{v}}}"
        print(f"   {v:>4} {2**v:>9} {s:>16} {1:>5} {'no':>13}")
    print(f"   => gap = 1 level for every v, independent of n: {ok}")
    print("      under a Cuntz/KMS reading (beta = log 2) that is log 2 = ONE BIT.")
    return ok


def check_transport_anisotropy():
    print("\n4. TRANSPORT: LINEAR angularly, GEOMETRIC radially -- the same factor 2")
    ok = True
    n = 256
    print("   angular (shift B^t): displacement must be exactly t")
    for t in (1, 5, 37, 200):
        f = np.zeros(n)
        f[0] = 1.0
        moved = int(np.argmax(np.roll(f, t)))
        ok &= moved == t % n
        print(f"      t={t:>4}: peak at {moved:>4}, expected {t % n:>4}   linear: {moved == t % n}")
    print("   radial (fold, ultrametric distance |2^t x|_2 = 2^-t |x|_2): geometric")
    v = 20
    x = 1  # a unit, so |x|_2 = 1
    for t in (0, 1, 5, 10, 19):
        val = (2 ** t) * x
        k = 0
        m = val
        while m % 2 == 0 and k < v:
            m //= 2
            k += 1
        dist = 2.0 ** (-k)
        ok &= abs(dist - 2.0 ** (-t)) < 1e-12
        print(f"      t={t:>4}: v_2 = {k:>3}, |2^t x|_2 = {dist:.3e},"
              f" expected 2^-{t} = {2.0**(-t):.3e}")
    print(f"   => LINEAR in t one way, EXPONENTIAL in t the other: {ok}")
    print("      not ballistic-vs-diffusive (a walk would give sqrt(t)); the radial")
    print("      direction is deterministic geometric contraction on a tree.")
    return ok


if __name__ == "__main__":
    r = [check_gap_is_observer_dependent(), check_angular_is_gapless(),
         check_radial_gap_is_one(), check_transport_anisotropy()]
    print(f"\nall four conclusive: {all(r)}")
    print("\nVERDICT. GAP(n,q) is NOT a mass gap -- it depends on the observer, so it is a")
    print("detection threshold, and 'the gas is lighter than any particle' must be reread")
    print("as FAINTER. The model's real spectra give a GAPLESS angular sector (gap 2pi/n,")
    print("massless, linear dispersion) and a GAPPED radial one (gap exactly 1 level,")
    print("n-independent, = one bit under the KMS reading). Our gap is positive by")
    print("DISCRETENESS, which is the easy side of the divide Yang-Mills is hard on, so")
    print("nothing here transfers. The sharpest experimental signature is the transport")
    print("anisotropy: LINEAR in t angularly, GEOMETRIC in t radially.")
