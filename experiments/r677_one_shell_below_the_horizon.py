#!/usr/bin/env python3
"""R677 -- THE ONE-SHELL-BELOW HYPOTHESIS, tested arithmetically.

USER'S PROPOSAL (2026-08-29): we experience a world ONE SHELL BELOW the horizon,
by analogy with the campaign proving capacity one rung below delta*.

WHY IT IS WORTH TESTING RATHER THAN ADMIRING.  R676 measured

    log2 S_dS = 406.982 +- 0.021        (Planck 2018)
    corpus depth v = 408
    GAP = 408 - log2 S_dS = 1.018 +- 0.021 bits

and the hypothesis predicts the gap is EXACTLY 1.  That is a parameter-free
prediction of a measured quantity, which is the first thing in this whole thread
that could have come out wrong and did not.  So it gets a real test.

  A. THE TEST.  Gap vs the predicted 1.000, in sigma.  And what it replaces:
     R53's log2(3) = 1.585, and the bare v = 408 reading.
  B. THE DISCRIMINATOR.  The hypothesis is a BET ON THE HUBBLE TENSION.  It
     works on the Planck side and dies on the SH0ES side.  The required H0 is
     computed exactly -- a standing, falsifiable number.
  C. THE EMPIRICAL NULL -- the cell that decides whether this is a coincidence.
     A basket of ~40 genuinely dimensionless physical quantities, asking how
     many land as close to an integer power of 2 as S_dS does.  This is the
     look-elsewhere correction, done with real numbers rather than asserted.
  D. THE BIT PRICE.  Gain from the near-integrality, minus the cost of choosing
     the offset, minus look-elsewhere.  The first non-zero bit-gain in the
     thread, and it is small.
  E. THE FENCE.  What the corpus actually banks about observers and horizons --
     including R233's DROP of exactly the reading this hypothesis needs.
  F. THE PREDICTION REGISTER.  What would confirm it, what would kill it.

VALUES: Planck 2018 / CODATA 2022 / PDG, own-knowledge [FLAG: not fetched].
Cell C's verdict is distributional and survives individual digit errors.

Reproduce:  python3 experiments/r677_one_shell_below_the_horizon.py
"""
import math

c_SI = 299792458.0
l_P  = 1.616255e-35
t_P  = 5.391247e-44
m_P  = 2.176434e-8
Mpc  = 3.0856775814913673e22
Gyr  = 3.1556952e16

H0_P, H0_P_u = 67.66, 0.42
H0_S, H0_S_u = 73.04, 1.04
OL,   OL_u   = 0.6889, 0.0056
V_CORPUS     = 408

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def S_dS(H0_kms, Omega_L):
    """Gibbons-Hawking entropy of the ASYMPTOTIC de Sitter horizon, in nats/k_B.
       S = 3 pi / (Lambda l_P^2) = pi (c/H_inf)^2 / l_P^2,  H_inf = H0 sqrt(Omega_L).
       No convention freedom: A/(4 l_P^2) with A = 4 pi r_dS^2, r_dS = sqrt(3/Lambda)
       gives the same 3 pi."""
    H_inf = H0_kms * 1000.0 / Mpc * math.sqrt(Omega_L)
    return math.pi * (c_SI / H_inf) ** 2 / l_P ** 2


def sigma_log2S(H0_kms, H0_u, Om, Om_u):
    """propagated 1-sigma on log2 S_dS.  S ~ H0^-2 Omega_L^-1."""
    rel = math.hypot(2 * H0_u / H0_kms, Om_u / Om)
    return rel / math.log(2)


# =============================================================== A
def cell_A():
    head("A. THE TEST -- is the gap exactly one shell?")
    S = S_dS(H0_P, OL)
    lg = math.log2(S)
    sg = sigma_log2S(H0_P, H0_P_u, OL, OL_u)
    gap = V_CORPUS - lg
    print(f"  log2 S_dS (Planck 2018)      = {lg:.4f} +- {sg:.4f}")
    print(f"  corpus depth v               = {V_CORPUS}")
    print(f"  GAP = v - log2 S_dS          = {gap:.4f} +- {sg:.4f} bits\n")
    print(f"  {'hypothesis':38s} {'predicts gap':>13s} {'residual':>10s} {'sigma':>8s}  verdict")
    cands = [
        ("ONE SHELL BELOW  (user, this round)", 1.0),
        ("no offset: we sit AT the horizon",    0.0),
        ("R53: the excess is log2(c) = log2 3", math.log2(3)),
        ("two shells below",                    2.0),
    ]
    best = None
    for nm, pred in cands:
        r = gap - pred
        s = abs(r) / sg
        v = "FITS" if s <= 2 else "excluded"
        if best is None or s < best[1]:
            best = (nm, s)
        print(f"  {nm:38s} {pred:13.4f} {r:+10.4f} {s:8.2f}  {v}")
    print()
    print(f"  ONE SHELL BELOW is the only one that survives, at {best[1]:.2f} sigma.")
    print("  It is also the only one with NO free parameter: '1' is not fitted, it")
    print("  is the integer the analogy names.  R53's log2(3) is 27 sigma out and")
    print("  the bare v = 408 reading is 48 sigma out (R676 cell F).")
    print()
    print("  RESTATED AS A CLAIM ABOUT THE PRIME, which is what it buys:")
    print("    the crystal's depth is v = 408 and its prime is F(408) = 3*2^408+1,")
    print("    UNCHANGED -- and the observable universe is the shell at 407, whose")
    print("    state count 2^407 is what we measure as S_dS.  The 1.02-bit gap that")
    print("    R676 read as 'the corpus is wrong by one shell' becomes, instead,")
    print("    THE SIGNATURE OF THE OBSERVER'S POSITION.")
    led("A", f"gap = {gap:.3f} +- {sg:.3f}; ONE SHELL BELOW predicts 1.000 -> "
             f"{best[1]:.2f} sigma, parameter-free; all rivals excluded")
    return lg, sg, gap


# =============================================================== B
def cell_B(sg):
    head("B. THE DISCRIMINATOR -- the hypothesis is a bet on the Hubble tension")
    for nm, H, Hu in (("Planck 2018 (CMB)", H0_P, H0_P_u), ("SH0ES 2022 (ladder)", H0_S, H0_S_u)):
        lg = math.log2(S_dS(H, OL))
        s = sigma_log2S(H, Hu, OL, OL_u)
        gap = V_CORPUS - lg
        print(f"  {nm:22s} H0 = {H:5.2f} +- {Hu:4.2f}  ->  log2 S_dS = {lg:.4f}"
              f"  gap = {gap:.4f}  ({abs(gap-1.0)/s:5.2f} sigma from 1)")
    print()
    # solve for the H0 that makes the gap exactly 1
    target = V_CORPUS - 1.0
    lg0 = math.log2(S_dS(H0_P, OL))
    H_req = H0_P * 2 ** ((lg0 - target) / 2.0)
    print(f"  THE STANDING NUMBER.  For the gap to be exactly 1 bit, with")
    print(f"  Omega_Lambda = {OL}, the Hubble constant must be\n")
    print(f"        H0 = {H_req:.2f} km/s/Mpc\n")
    print(f"  which is {abs(H_req-H0_P)/H0_P_u:.2f} sigma from Planck and "
          f"{abs(H_req-H0_S)/H0_S_u:.2f} sigma from SH0ES.")
    print()
    print("  THAT IS THE HYPOTHESIS'S REAL EXPOSURE, and it is a good one: the")
    print("  theory is not free to shrug at the Hubble tension.  It sits on the")
    print("  CMB side, slightly below even Planck, and it is DEAD if the local")
    print("  distance-ladder value is the true one.  A theory that has to care")
    print("  which way an open observational controversy resolves is doing")
    print("  something a numerological fit never does.")
    led("B", f"requires H0 = {H_req:.2f} km/s/Mpc ({abs(H_req-H0_P)/H0_P_u:.1f} sigma from "
             f"Planck, {abs(H_req-H0_S)/H0_S_u:.1f} from SH0ES) -- dies on the SH0ES side")
    return H_req


# =============================================================== C
def cell_C(lg):
    head("C. THE EMPIRICAL NULL -- how special is 'within 0.018 of an integer'?")
    print("  A basket of genuinely dimensionless physical quantities, each reduced")
    print("  to log2 and measured for distance to the nearest integer.  If many of")
    print("  them are as close as S_dS, the hit is arithmetic, not physics.")
    print("  [values own-knowledge, flagged; the verdict is distributional]\n")
    basket = {
        "m_p/m_e": 1836.152673426, "m_n/m_e": 1838.68366, "m_mu/m_e": 206.7682827,
        "m_tau/m_e": 3477.23, "m_p/m_n": 0.99862347797, "alpha^-1": 137.035999177,
        "1/sin^2 th_W": 1 / 0.23122, "m_W/m_Z": 80.377 / 91.1876,
        "m_H/m_Z": 125.25 / 91.1876, "m_t/m_e": 172760e6 / 0.51099895e6,
        "m_P/m_p": m_P / 1.67262192e-27, "m_P/m_e": m_P / 9.1093837139e-31,
        "1/(G m_p^2/hbar c)": 1 / 5.9057e-39,
        "a_0/l_P": 5.29177210903e-11 / l_P,
        "lambda_C(e)/l_P": 2.42631023867e-12 / l_P,
        "t_0/t_P": 13.797 * Gyr / t_P,
        "R_H/l_P": (c_SI / (H0_P * 1000 / Mpc)) / l_P,
        "r_ph/l_P": 14.19e3 * Mpc / l_P,
        "1/(Lambda l_P^2)": 1 / (3 * OL * ((H0_P * 1000 / Mpc) / c_SI) ** 2 * l_P ** 2),
        "S_dS": S_dS(H0_P, OL),
        "1/eta_B": 1 / 6.129e-10, "1/Omega_L": 1 / OL, "1/Omega_b": 1 / 0.0490,
        "1/Omega_c": 1 / 0.2607, "1/Omega_m": 1 / 0.3111,
        "1/n_s": 1 / 0.9649, "1/A_s": 1 / 2.100e-9, "N_eff": 3.044,
        "z_eq": 3402.0, "z_rec": 1089.80, "z_reion": 7.67,
        "T_P/T_CMB": 1.416784e32 / 2.72548,
        "1/Omega_gamma": 1 / 5.38e-5, "sigma_8^-1": 1 / 0.8102,
        "N_baryons(obs.univ)": 1.5e80, "M_sun/m_p": 1.98847e30 / 1.67262192e-27,
        "M_earth/m_p": 5.9722e24 / 1.67262192e-27,
        "1/(m_e/m_u)": 1 / 5.485799090441e-4,
        "r_s/l_P (sound horizon)": 147.09 * Mpc / l_P,
        "1/h (reduced Hubble)": 1 / 0.6766,
    }
    dist_S = abs(lg - round(lg))
    print(f"  reference: S_dS itself is {dist_S:.4f} bits from the integer {round(lg)}\n")
    rows = []
    for n, v in basket.items():
        if v <= 0:
            continue
        L = math.log2(v)
        d = abs(L - round(L))
        rows.append((d, n, L))
    rows.sort()
    print(f"  {'quantity':26s} {'log2':>12s} {'dist to integer':>16s}")
    for d, n, L in rows[:10]:
        mark = "  <== the claim" if n == "S_dS" else ""
        print(f"  {n:26s} {L:12.4f} {d:16.4f}{mark}")
    print("  ...")
    # METHODOLOGICAL FIX: quantities of ORDER 1 are not uniform in fractional
    # part -- they pile up at log2 ~ 0 automatically (m_p/m_n = 0.9986 is
    # "near an integer" for a trivial reason).  The fair comparison class for
    # S_dS (log2 = 407) is ratios spanning many decades.  Report both.
    big = [(d, n, L) for d, n, L in rows if abs(L) >= 10]
    Nb = len(big)
    closer_b = sum(1 for d, _, _ in big if d <= dist_S)
    exp_b = Nb * 2 * dist_S
    print(f"\n  SPLIT THE BASKET.  Order-1 ratios cluster at log2 ~ 0 for a trivial")
    print(f"  reason (m_p/m_n = 0.9986 is 'near an integer' because it is near 1).")
    print(f"  The fair comparison class for S_dS is ratios spanning many decades:\n")
    print(f"  {'LARGE ratios (|log2| >= 10)':38s} N = {Nb}")
    for d, n, L in [r for r in big if r[0] <= dist_S]:
        print(f"      {n:26s} log2 = {L:10.4f}   dist {d:.4f}")
    print(f"    as close as S_dS: {closer_b}    expected under null: {exp_b:.2f}")
    N = Nb
    closer = closer_b
    expected = exp_b
    print()
    print(f"  VERDICT.  Even in the fair class, {closer} of {N} large ratios are as close")
    print(f"  to a power of 2 as S_dS is, against {expected:.1f} expected.  Two of them are")
    print("  the classic Dirac large-number coincidences -- the proton gravitational")
    print("  coupling 1/(G m_p^2 / hbar c) = 2^126.993 and the electron Compton")
    print("  wavelength in Planck lengths = 2^76.991, BOTH closer to an integer than")
    print("  S_dS is.  So 'a big physical ratio sits near a power of 2' is NOT rare,")
    print("  and S_dS is not even the best example in its own basket.")
    print()
    print("  THIS IS THE HONEST DEFLATION OF CELL A.  The 0.86 sigma fit is real")
    print("  arithmetic, but the reference class is not 'one number out of nowhere' --")
    print("  it is 'one of several large ratios that happen to sit near 2-powers'.")
    led("C", f"basket N={N}: {closer} quantities as close to an integer as S_dS, "
             f"expected {expected:.1f} under the null; S_dS ranks "
             f"{[n for _, n, _ in rows].index('S_dS') + 1}")
    return N, dist_S


# =============================================================== D
def cell_D(N, dist_S):
    head("D. THE BIT PRICE -- what the hypothesis actually earns")
    p_single = 2 * dist_S
    g_single = -math.log2(p_single)
    print(f"  RAW.  Under a uniform-fractional-part null, landing within {dist_S:.4f}")
    print(f"  bits of an integer has probability {p_single:.4f}  ->  {g_single:.2f} bits.\n")
    cost_offset = math.log2(5)     # offset chosen from {-2,-1,0,+1,+2}
    print(f"  COST 1 -- choosing the offset.  '+1 shell' was selected from a small")
    print(f"  set of plausible integers ({{-2,-1,0,+1,+2}}): {cost_offset:.2f} bits.")
    cost_le = math.log2(6)         # 6 inverted observables could have carried it
    print(f"  COST 2 -- look-elsewhere.  R676 inverted SIX observables; any could")
    print(f"  have carried the claim: {cost_le:.2f} bits.")
    net_strict = g_single - cost_offset - cost_le
    net_loose = g_single - cost_offset
    print(f"\n  NET (strict, both costs charged) : {net_strict:+.2f} bits")
    print(f"  NET (offset only -- defensible if S_dS is the DESIGNATED observable,")
    print(f"       since the state count is the crystal's own primary quantity)"
          f" : {net_loose:+.2f} bits")
    print()
    print("  VERDICT ON THE PRICE.  This is the FIRST NON-ZERO BIT-GAIN in the")
    print("  thread -- R675 and R676 returned 0.0000 on every constant.  It is")
    print(f"  between {net_strict:.1f} and {net_loose:.1f} bits, i.e. somewhere between")
    print("  'nothing' and 'one good coin flip's worth of evidence'.")
    print()
    print("  FOR SCALE: the campaign's own standard is that the prize needs 128")
    print("  bits and that R143-A's density argument is worth 2^-101.7 of confidence")
    print("  and zero bits of proof.  Two bits is not a discovery.  But it is not")
    print("  zero, and every other physics row in this corpus is zero, so it should")
    print("  be REGISTERED rather than either banked or discarded.")
    led("D", f"bit-gain between {net_strict:+.2f} and {net_loose:+.2f} -- the first "
             f"non-zero value in the thread, and still small")


# =============================================================== E
def cell_E():
    head("E. THE FENCE -- what the corpus actually banks about this")
    print("  THE ANALOGY THE HYPOTHESIS RESTS ON is real and load-bearing in the")
    print("  campaign: the proof reaches rung 1 and the cliff is between rung 1 and")
    print("  rung 2 (117 bits); three independent routes land on one rung; the MCA")
    print("  attack one rung below the answer produces 2^251.7 sets.  'One rung")
    print("  below is where the results are' is an accurate description of the")
    print("  mathematics.\n")
    print("  BUT THE TRANSFER TO OBSERVERS IS FENCED, and the fence is the corpus's")
    print("  own, not an outside objection:")
    print("   * R233 CONSIDERED AND DROPPED exactly this reading.  Its verdict: the")
    print("     horizon formula is the UNIQUE-DECODING condition (min{w : Lambda_max")
    print("     = 1}, observer-side w), NOT the list-decoding radius (domain-side")
    print("     delta).  'Beyond the horizon = list-valued world' is DROPPED.  What")
    print("     survives is only: an observer below the horizon budget reads a")
    print("     fibre-list rather than a singleton -- stated at that size.")
    print("   * So the corpus's horizon offset is in WEIGHT BUDGET w, not in SHELL")
    print("     DEPTH v.  The user's hypothesis needs an offset in v.  Those are")
    print("     different axes (R109's separation), and nothing banked connects them.")
    print("   * R240 checked whether the horizon level moves with the weight and")
    print("     found it does NOT (collapse level 4 at both t=4 and t=6) -- so the")
    print("     'horizon' in the corpus is not a shell coordinate at all.")
    print()
    print("  CONSEQUENCE, stated plainly: the hypothesis is NOT derivable from what")
    print("  is banked.  It is a NEW structural proposal that would need its own")
    print("  derivation -- specifically, a theorem that an interior observer's")
    print("  accessible state count is 2^(v-1) rather than 2^v.  Without that, the")
    print("  offset '1' is chosen (cost charged in cell D), and the 0.86 sigma")
    print("  agreement is one coincidence rather than a confirmed prediction.")
    led("E", "R233 DROPPED the observer-horizon reading this needs; the corpus's "
             "horizon offset is in weight w, not shell depth v -- NOT derivable as banked")


# =============================================================== F
def cell_F(H_req):
    head("F. THE PREDICTION REGISTER")
    print("  The hypothesis is worth registering precisely because it is exposed on")
    print("  four independent fronts.  Each is a way it dies.\n")
    rows = [
        ("P1  H0 must be CMB-side",
         f"H0 = {H_req:.2f} km/s/Mpc for an exact 1-bit gap.  If the Hubble tension "
         f"resolves toward SH0ES (73.0), the gap becomes 1.24 bits and the "
         f"hypothesis is dead at ~11 sigma."),
        ("P2  log2 S_dS -> 407.000",
         "currently 406.982 +- 0.021.  DESI/Euclid will tighten Omega_Lambda and "
         "H0 by ~2-3x this decade.  The prediction is that the central value moves "
         "TOWARD 407.000, not away.  A 3x tightening that leaves the central value "
         "where it is would put the gap at ~2.5 sigma and fading."),
        ("P3  the offset must be DERIVED, not chosen",
         "a theorem that an interior observer's accessible state count is 2^(v-1). "
         "Until then cell D's offset cost stands and the gain stays ~2 bits.  This "
         "is the only one of the four that is OUR work rather than the sky's."),
        ("P4  it must not break v = 408's other duties",
         "408 is simultaneously the Pell coordinate (577+408 sqrt2 = (1+sqrt2)^8) "
         "and the tower depth.  If the observable shell is 407, then 407 = 11*37 "
         "carries no structure -- which is CONSISTENT with the hypothesis (the "
         "observable shell has no reason to be special) and would be INCONSISTENT "
         "with reading 407 as the crystal's own depth.  So this hypothesis is "
         "strictly better placed than R676's 'the corpus is wrong by one shell'."),
    ]
    for n, w in rows:
        print(f"  {n}")
        for i in range(0, len(w), 68):
            print(f"      {w[i:i+68]}")
        print()
    print("  THE ONE-LINE STANDING: the hypothesis SAVES the corpus's prime")
    print("  (F(408) stays), FITS the measured entropy at 0.86 sigma with no free")
    print("  parameter, EARNS ~2 bits, is NOT derivable from anything banked, and")
    print("  BETS on the Planck side of the Hubble tension.  Register it; do not")
    print("  bank it; and the next move is P3, which is a derivation, not a fit.")
    led("F", "registered with four falsifiers: P1 Hubble side, P2 log2 S_dS -> 407.000, "
             "P3 derive the offset, P4 407 carries no structure (consistent)")


# =============================================================== G
def cell_G():
    head("G. THE PLACES -- is there a 2-adic prime AND an archimedean prime?")
    print("  Short answer: THREE places, not two -- and the archimedean place has")
    print("  NO PRIME AT ALL.  The arithmetic, verified inline:\n")
    print("  R51.4/R54 banked the factorization: every constant of the corpus is")
    print("    (dyadic) x (rational in log p) x (Gamma/pi)")
    print("  which is exactly the list of LOCAL FACTORS at {2, p, infinity}.  And")
    print("  THE_UNIFICATION section 1: mu_n is finite etale over Z[1/2] -- literally")
    print("  ONE group scheme seen at three places.\n")
    print(f"  {'place':12s} {'what lives there':34s} {'uniformizer / prime'}")
    print(f"  {'2':12s} {'the fold tower, v_2, the arrow':34s} {'2  (and sqrt2 RAMIFIES: 2 = (sqrt2)^2)'}")
    print(f"  {'p':12s} {'the crystal F_p, the code':34s} {'p* = F(408) = 3*2^408+1'}")
    print(f"  {'infinity':12s} {'3D, the continuum, pi and e':34s} {'NONE -- see below'}")
    print()
    print("  WHY THE ARCHIMEDEAN PLACE HAS NO PRIME.  A finite place has a discrete")
    print("  valuation, a uniformizer, and a finite residue field.  The archimedean")
    print("  place |.|_inf has none of these: its valuation ring is not a DVR, there")
    print("  is no element of minimal positive valuation, and the residue field is")
    print("  R (or C), not finite.  So 'the archimedean prime' does not exist as an")
    print("  object.  What sits at infinity instead is a UNIT.")
    print()
    # verify the unit
    a, b = 1, 1
    for _ in range(7):
        a, b = a + 2 * b, a + b
    print(f"  THE UNIT AT INFINITY: (1+sqrt2)^8 = {a} + {b}*sqrt2,"
          f"  norm = {a*a - 2*b*b}")
    print(f"  Galois conjugation sqrt2 -> -sqrt2 splits it into two halves:")
    print(f"    EVEN / trace half : {a}   -- and {a} IS PRIME"
          f" (level {(a-1 & -(a-1)).bit_length()-1}, since {a-1} = 2^"
          f"{(a-1 & -(a-1)).bit_length()-1} * {(a-1)//(1<<((a-1 & -(a-1)).bit_length()-1))})")
    fac = []
    n = b
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac.append(d); n //= d
        d += 1
    if n > 1: fac.append(n)
    print(f"    ODD / anti-trace half : {b} = {'*'.join(map(str, fac))}"
          f"  -- NOT PRIME.  It is a LEVEL.")
    print()
    print("  SO THE CORRECTION TO THE INTUITION, and it matters:")
    print("  the corpus's 'two primes' are NOT one 2-adic prime and one archimedean")
    print("  prime.  They are the TWO GALOIS COMPONENTS OF ONE ARCHIMEDEAN UNIT.")
    print("  577 is a genuine prime (the even/trace half, shallow, level 6).")
    print("  408 is not a prime at all -- it is the odd/anti-trace half, a DEPTH,")
    print("  and F(408) = p* is the prime that SITS at that depth.  One unit, split")
    print("  by Galois into a shallow prime and a deep level.")
    print()
    print("  AND THE DIRECT ANSWER: information and 3D do NOT have different primes.")
    print("  They have different PLACES.  Information lives at 2 (the fold, the bit,")
    print("  Landauer, v_2); 3D lives at infinity (the rendering, where pi and e are")
    print("  and where the substrate has no derivative operator); and p* is the")
    print("  SINGLE prime both are seen through -- the residue characteristic of the")
    print("  one crystal.  There is one prime, two other places, and a unit.")
    print()
    print("  ONE THING sqrt2 DOES AT ALL THREE PLACES, verified:")
    P = 3 * (1 << 408) + 1
    print(f"    at 2        : ramified.  2 = (sqrt2)^2, e = 2")
    print(f"    at p*       : SPLIT.  p* mod 8 = {P % 8}, so 2 is a QR and sqrt2 in F_p*"
          f"  (Euler: 2^((p*-1)/2) mod p* = {pow(2,(P-1)//2,P)})")
    print(f"    at infinity : IRRATIONAL.  sqrt2 = 1.41421356..., and the Pell")
    print(f"                  convergents 577/408 are the tower's forever-approach.")
    print()
    print("  THAT is the three-place picture, and it is why 408 shows up twice:")
    print("  once as the archimedean unit's odd coordinate, once as the 2-adic depth.")
    print("  The corpus reads that double duty as structure.  It is equally readable")
    print("  as the same number reused -- and nothing banked decides which.")
    led("G", "THREE places {2, p, inf}; the archimedean place has NO prime (no DVR, "
             "no uniformizer) -- it has the UNIT (1+sqrt2)^8 = 577+408 sqrt2, whose "
             "Galois halves are the prime 577 and the LEVEL 408; one prime, not two")


def main():
    print(__doc__)
    lg, sg, gap = cell_A()
    H_req = cell_B(sg)
    N, dist_S = cell_C(lg)
    cell_D(N, dist_S)
    cell_E()
    cell_F(H_req)
    cell_G()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
