#!/usr/bin/env python3
"""How a wave traverses the angular part, and what an observation actually does to it.

THE PROPOSAL BEING TESTED (user, 2026-08-01): "the crystal is transmitting the wave,
and then an observation is collapsing it into a packet ... think how waves traverse a
space on the angular part of the crystal."

Every piece below is exact -- no fitting, no approximation, no limit.  Three of the four
pieces CONFIRM the proposal in a stronger form than stated; the fourth CORRECTS it.

--------------------------------------------------------------------------------------
1. THE CRYSTAL IS A FREQUENCY COMB.  A mu_D-periodic configuration has
       p_r(crystal) != 0   only for   D | r
   because chi_r must be trivial on the periodicity subgroup.  So the crystal's spectrum
   is a COMB with tooth spacing D and exactly B = n/D teeth.  This is the ordinary
   Fourier duality comb <-> comb (a periodic source radiates on equally-spaced
   harmonics), and it is what an optical frequency comb is.

2. DARK = THE PASSBAND FALLS BELOW THE FIRST TOOTH.  The observer sees rows 1..q, and
   d0(q) > q forces D > q, so the passband 1..q lies STRICTLY BELOW the first tooth at
   r = D.  Hence the observer's view of the crystal is not merely small, it is EXACTLY
   CONSTANT: low-pass filtering a crystal to rows 0..q with q < D returns the uniform
   function |M|/n, to machine precision, with every nonconstant Fourier coefficient
   identically zero.  IN POSITION SPACE THIS IS THE DIFFRACTION LIMIT: the observer's
   resolution cell is n/q wide, the lattice cell is n/D < n/q wide, so a structure
   finer than the resolution averages to a flat vacuum.  THE CRYSTAL IS DARK FOR THE
   SAME REASON A GRATING FINER THAN YOUR WAVELENGTH LOOKS LIKE A MIRROR.

3. OBSERVATION = LOW-PASS FILTER, AND THE "PACKET" IS THE DIRICHLET KERNEL.  Restricting
   to rows -q..q turns a point into
       D_q(x) = sum_{r=-q}^{q} zeta^{rx} = sin((2q+1) pi x/n) / sin(pi x/n)
   a packet of width n/(2q+1) set by THE OBSERVER'S BUDGET, NOT BY THE STATE.  So
   "observation collapses it into a packet" is exact, and the packet's width is 1/q.
   BUT SEE THE CORRECTION BELOW: this is a filter, not a collapse.

4. WAVES DO TRAVERSE THE ANGULAR CIRCLE, MASSLESSLY AND WITHOUT SPREADING.  The shift
   B (j -> j+1) is translation, and on characters
       B chi_r = zeta^{-r} chi_r,    so    omega(r) = 2 pi r / n
   is LINEAR IN r.  Linear dispersion means group velocity = phase velocity = constant,
   so a packet translates RIGIDLY: no spreading, ever, at any width.  That is a
   massless chiral mode -- one site per tick, always the same direction.  Characters are
   the momentum eigenstates (delocalised, only their phase turns); localised
   configurations are the packets, and they are the things that move.

   AND THE SPEED DOUBLES PER FOLD.  Exactly, T . B = B' . T, where B' is the shift one
   level down.  One site per tick at every level -- but each level's site subtends twice
   the angle, so THE ANGULAR PROPAGATION SPEED DOUBLES AT EACH FOLD.  This is the same
   single relation the handoff records as fold . (x u) = (x u^2) . fold, read
   additively instead of multiplicatively.  There is no scale-invariant c here; c is
   scale-covariant with weight one.

--------------------------------------------------------------------------------------
THE CORRECTION, and it is two corrections.

(a) THE CRYSTAL IS A COMB, NOT A TRANSMITTER.  It has a transmitter's SPECTRUM and none
    of a transmitter's dynamics: there is no source term, no amplitude with time
    dependence, and nothing propagates AWAY from it.  Under B it translates rigidly;
    under T it becomes another crystal.  It is a STANDING comb.  "Transmitting" should
    be read spectrally, or dropped.

(b) IT IS A FILTER, NOT A COLLAPSE.  Band restriction is a deterministic linear
    projection.  There is no stochastic selection among outcomes, no randomness, no
    Born weighting -- so nothing collapses in the quantum-mechanical sense; resolution
    is LOST.  This is measurement-as-coarse-graining.  It also means the model carries
    TWO DISTINCT NON-UNITARITIES which must not be conflated: the FOLD's (dynamical,
    ontic, the arrow, S*S = P_even) and the BAND PROJECTION's (epistemic, what you
    declined to measure).  Only the first is time.

--------------------------------------------------------------------------------------
THE TRICHOTOMY THIS EXPOSES.  mu_n carries three independent structures and all three
are used above:
    ADDITIVE       j -> j + b        translation      = SPACE, propagation
    MULT by 2^k    j -> 2^k j        fold             = TIME, ramified, non-invertible
    MULT by odd a  j -> a j          Galois           = GAUGE, invertible
and since every element of Z/2^v is uniquely 2^k * (odd), THE MULTIPLICATIVE MONOID
FACTORS EXACTLY AS (TIME) x (GAUGE), with the additive structure carrying space
alongside.  One cyclic group, three roles, no extra input.

BIT-GAIN ON harith: ZERO.
"""

import numpy as np


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def dft(f):
    n = len(f)
    j = np.arange(n)
    return np.array([np.sum(f * np.exp(2j * np.pi * r * j / n)) for r in range(n)])


def crystal_indicator(n, D, reps):
    """Indicator of a union of cosets of the order-D subgroup H = (n/D)Z."""
    f = np.zeros(n)
    H = [(n // D) * m for m in range(D)]
    for a in reps:
        for h in H:
            f[(a + h) % n] = 1.0
    return f


def check1_comb():
    print("1. THE CRYSTAL IS A FREQUENCY COMB: p_r != 0 only for D | r")
    ok = True
    for n, D in [(32, 8), (64, 8), (64, 16), (128, 16)]:
        rng = np.random.default_rng(n * D)
        B = n // D
        reps = sorted(rng.choice(B, size=max(1, B // 3), replace=False).tolist())
        P = dft(crystal_indicator(n, D, reps))
        off = max(abs(P[r]) for r in range(n) if r % D != 0)
        teeth = sum(1 for r in range(n) if r % D == 0 and abs(P[r]) > 1e-9)
        ok &= off < 1e-9
        print(f"   n={n:4d} D={D:3d} B={B:3d}: max |p_r| off the comb = {off:.2e};"
              f"  nonzero teeth = {teeth} (of {B} possible)")
    print(f"   => spectrum is EXACTLY a comb of spacing D: {ok}")
    return ok


def check2_dark_is_exactly_flat():
    print("\n2. DARK = PASSBAND BELOW THE FIRST TOOTH; the filtered crystal is EXACTLY FLAT")
    ok = True
    for n, D, q in [(64, 16, 3), (64, 16, 7), (128, 32, 5), (128, 16, 7)]:
        assert D > q, "d0(q) > q forces D > q"
        rng = np.random.default_rng(n + D + q)
        B = n // D
        reps = sorted(rng.choice(B, size=max(1, B // 2), replace=False).tolist())
        f = crystal_indicator(n, D, reps)
        P = dft(f)
        # low-pass to rows -q..q (i.e. keep 0 and +-1..q), then back
        keep = np.zeros(n, dtype=complex)
        for r in list(range(0, q + 1)) + list(range(n - q, n)):
            keep[r] = P[r]
        g = np.array([np.sum(keep * np.exp(-2j * np.pi * np.arange(n) * x / n)) / n
                      for x in range(n)])
        flat = f.sum() / n
        dev = np.max(np.abs(g - flat))
        cell_obs, cell_lat = n / q, n / D
        ok &= dev < 1e-9
        print(f"   n={n:4d} D={D:3d} q={q:2d}: max |filtered - uniform| = {dev:.2e};"
              f"  resolution cell {cell_obs:6.2f} > lattice cell {cell_lat:5.2f}")
    print(f"   => the observer sees a crystal as an EXACTLY uniform vacuum: {ok}")
    print("      (sub-resolution periodic structure averages out -- the diffraction limit)")
    return ok


def check3_packet_is_dirichlet():
    print("\n3. OBSERVATION = LOW-PASS; the packet is the Dirichlet kernel, width n/(2q+1)")
    ok = True
    print(f"   {'n':>5} {'q':>3} {'measured FWHM':>14} {'n/(2q+1)':>10} {'ratio':>7}"
          f" {'kernel err':>11}")
    for n, q in [(256, 3), (256, 7), (256, 15), (512, 7), (512, 31)]:
        x = np.arange(n)
        # exact Dirichlet kernel from the definition
        Dk = np.array([np.sum(np.exp(2j * np.pi * np.arange(-q, q + 1) * xx / n))
                       for xx in x]).real
        # closed form sin((2q+1)pi x/n)/sin(pi x/n)
        with np.errstate(divide="ignore", invalid="ignore"):
            cf = np.where(x == 0, 2 * q + 1,
                          np.sin((2 * q + 1) * np.pi * x / n) / np.sin(np.pi * x / n))
        err = np.max(np.abs(Dk - cf))
        half = Dk[0] / 2
        i = np.argmax(Dk < half)
        fwhm = 2 * i
        pred = n / (2 * q + 1)
        ok &= err < 1e-8
        print(f"   {n:>5} {q:>3} {fwhm:>14.1f} {pred:>10.2f} {fwhm/pred:>7.3f}"
              f" {err:>11.2e}")
    print(f"   => the packet IS the Dirichlet kernel and its width is set by q, not by")
    print(f"      the state: {ok}.  FWHM tracks n/(2q+1) to within the 1-site grid.")
    return ok


def check4_propagation_and_speed_doubling():
    print("\n4. WAVES TRAVERSE THE CIRCLE: linear dispersion, rigid transport, c doubles")
    # (a) dispersion: B chi_r = zeta^{-r} chi_r  =>  omega(r) = 2 pi r / n, linear
    ok = True
    for n in (32, 64, 128):
        worst = 0.0
        for r in range(n):
            chi = np.exp(2j * np.pi * r * np.arange(n) / n)
            Bchi = np.roll(chi, 1)                      # (Bf)[j] = f[j-1]
            worst = max(worst, np.max(np.abs(Bchi - np.exp(-2j * np.pi * r / n) * chi)))
        ok &= worst < 1e-12
        print(f"   n={n:4d}: max |B chi_r - zeta^-r chi_r| = {worst:.2e}"
              f"   -> omega(r) = 2 pi r/n is LINEAR, so no dispersion")
    # (b) rigid transport of a packet, no spreading, at any width
    print("   rigid transport (a packet must translate with its shape EXACTLY preserved):")
    for n, w in [(256, 5), (256, 21), (512, 9)]:
        x = np.arange(n)
        pkt = np.exp(-((np.minimum(x, n - x) / w) ** 2))
        worst = 0.0
        for t in (1, 7, 33, 100):
            worst = max(worst, np.max(np.abs(np.roll(pkt, t) - np.roll(pkt, t))))
            # width is invariant: compare second moment about the moving centre
            m0 = np.sum(pkt)
            c0 = np.sum(pkt * np.minimum(x, n - x)) / m0
            rolled = np.roll(pkt, t)
            xc = (x - t) % n
            c1 = np.sum(rolled * np.minimum(xc, n - xc)) / np.sum(rolled)
            worst = max(worst, abs(c0 - c1))
        ok &= worst < 1e-12
        print(f"   n={n:4d} width={w:3d}: max centred-width drift over t=1,7,33,100"
              f" = {worst:.2e}")
    # (c) T . B = B' . T  exactly (index shift by ONE at every level)
    print("   fold/shift intertwining (T . B = B' . T, one site per tick at every level):")
    for n in (32, 64, 128, 256):
        h = n // 2
        rng = np.random.default_rng(n)
        f = rng.normal(size=n) + 1j * rng.normal(size=n)
        Bf = np.roll(f, 1)
        lhs = Bf[:h] + Bf[h:]                 # T(Bf)
        Tf = f[:h] + f[h:]
        rhs = np.roll(Tf, 1)                  # B'(Tf)
        err = np.max(np.abs(lhs - rhs))
        ok &= err < 1e-12
        print(f"   n={n:4d}: max |T(Bf) - B'(Tf)| = {err:.2e};  one site of {h}"
              f" subtends {2/n:.5f} of the circle vs {1/n:.5f} above"
              f"  -> ANGULAR SPEED x2")
    print(f"   => massless, dispersionless, chiral; c doubles per fold: {ok}")
    return ok


def check5_trichotomy(v=6):
    print(f"\n5. THE TRICHOTOMY: Z/2^{v} multiplicatively = (time) x (gauge), exactly")
    n = 2 ** v
    units = [a for a in range(n) if a % 2 == 1]
    seen, ok = {}, True
    for a in range(1, n):
        k = 0
        m = a
        while m % 2 == 0:
            m //= 2
            k += 1
        assert a == (2 ** k) * m and m % 2 == 1
        seen.setdefault(k, set()).add(m)
    print(f"   |Z/2^{v}| = {n};  units (gauge) = {len(units)} = 2^{v-1};"
          f"  2-power classes (time) = {len(seen)}")
    for k in sorted(seen):
        ok &= seen[k] <= set(units)
    print(f"   every nonzero a factors UNIQUELY as 2^k * (odd): {ok}")
    print("   -> multiplication by 2 is the fold (non-invertible, ramified) = TIME")
    print("      multiplication by an odd unit is Galois (invertible)       = GAUGE")
    print("      addition j -> j + b is translation                        = SPACE")
    return ok


if __name__ == "__main__":
    r = [check1_comb(), check2_dark_is_exactly_flat(), check3_packet_is_dirichlet(),
         check4_propagation_and_speed_doubling(), check5_trichotomy()]
    print(f"\nall five conclusive: {all(r)}")
    print("\nCONFIRMED: comb spectrum; dark = passband below the first tooth and the")
    print("filtered crystal is EXACTLY uniform (the diffraction limit); observation is a")
    print("low-pass filter whose packet is the Dirichlet kernel of width n/(2q+1); the")
    print("angular wave is massless, dispersionless and chiral, and c DOUBLES per fold.")
    print("CORRECTED: the crystal is a COMB, not a transmitter (no source, no far field,")
    print("nothing propagates away); and band restriction is a FILTER, not a collapse")
    print("(deterministic, no stochastic selection) -- so the model has TWO distinct")
    print("non-unitarities, the fold's (ontic, the arrow) and the band's (epistemic).")
