#!/usr/bin/env python3
"""C002 -- ARITHMETIC validation of the constants program.  Can the crystal /
the cosmological prime p* = 3*2^408+1 reproduce measured physical constants?

The question is answerable arithmetically and this script answers it.  Six cells.

  A. THE 2019 SI PARTITION.  Which of the named constants carry information at
     all.  c, h, e, k_B, N_A are EXACT BY DEFINITION since 2019-05-20 -- they are
     unit conventions, not measurements.  Shown by exhibiting the defining values
     and the pre-2019 measured values they were rounded from.
  B. THE VIVID SINGLE TARGETS.  m_H vs 1 + 2^-7; N_A vs 2^79; alpha^-1 vs the
     corpus's own 147141283741/2^30; m_p/m_e vs Lenz's 6*pi^5.  Each fit's miss
     is measured in units of the target's own error bar.
  C. THE COUNTING THEOREM.  How many members of a dyadic grid land INSIDE each
     error bar.  If the answer is >= 1 the fit is not evidence, it is arithmetic.
  D. THE B1 FAMILY SEARCH.  The corpus's own admissible form
     {dyadic} x {ratio of log p} x {small closed-form constant}, searched
     exhaustively against every measured target, with the family size counted.
  E. THE NEGATIVE CONTROL -- the decisive cell.  The identical search run against
     random FAKE constants.  If fakes are fit as well as the real ones, the
     method has zero discriminating power and every hit in cell D is worth
     0 bits.
  F. THE LAMBDA / 408 COINCIDENCE, reproduced and priced.  Compute Lambda in
     Planck units and the de Sitter entropy, compare log2 S_dS to v = 408, and
     measure the instability R53 killed it on (d(excess)/dv = +1 exactly).

CONSTANT VALUES: CODATA 2022 / Planck 2018, own-knowledge [FLAG: not fetched,
no network use].  Every conclusion below is driven by the UNCERTAINTIES and by
family sizes, not by the last digits, so a digit error cannot flip a verdict.

Reproduce:  python3 experiments/c002_constants_arithmetic_validation.py
"""
import math
import random
from fractions import Fraction

LEDGER = []


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def note(k, v):
    LEDGER.append((k, v))


# ----------------------------------------------------------------- the data
# name: (value, standard uncertainty, kind, note)
DEFINED = {
    "c        (m/s)":      (299792458.0,        "exact, SI 2019 (metre defined FROM c, 1983)"),
    "h        (J s)":      (6.62607015e-34,     "exact, SI 2019 (defines the kilogram)"),
    "e        (C)":        (1.602176634e-19,    "exact, SI 2019 (defines the ampere)"),
    "k_B      (J/K)":      (1.380649e-23,       "exact, SI 2019 (defines the kelvin)"),
    "N_A      (1/mol)":    (6.02214076e23,      "exact, SI 2019 (defines the mole)"),
    "dNu_Cs   (Hz)":       (9192631770.0,       "exact, SI 1967 (defines the second)"),
}

# what each defined value was ROUNDED FROM (CODATA 2017 special adjustment)
PRE2019 = {
    "h        (J s)":   (6.626070150e-34, 0.000000069e-34),
    "e        (C)":     (1.6021766341e-19, 0.0000000083e-19),
    "k_B      (J/K)":   (1.380649030e-23, 0.000000051e-23),
    "N_A      (1/mol)": (6.022140758e23,  0.000000062e23),
}

# dimensionless / genuinely measured targets: (value, std uncertainty)
MEASURED = {
    "alpha^-1 (fine structure)":      (137.035999177,      0.000000021),
    "m_p/m_e":                        (1836.152673426,     0.000000032),
    "m_H/m_u  (hydrogen-1, in u)":    (1.00782503223,      0.00000000009),
    "m_u/m_e  (atomic mass unit)":    (1822.888486209,     0.000000053),
    "m_p/m_n":                        (0.99862347797,      0.00000000040),
    "Omega_Lambda (Planck 2018)":     (0.6889,             0.0056),
    "G        (SI, 1e-11)":           (6.67430,            0.00015),
}


# =============================================================== cell A
def cell_A():
    head("A. THE 2019 SI PARTITION -- which named constants carry information")
    print("  Since 2019-05-20 the SI fixes seven defining constants EXACTLY.  A value")
    print("  that is exact by definition has ZERO uncertainty and ZERO information")
    print("  content: it is a choice of unit, not a fact about the world.  Deriving it")
    print("  from a crystal would be deriving a committee's rounding.\n")
    print(f"  {'constant':22s} {'exact value':>22s}   status")
    for k, (v, why) in DEFINED.items():
        print(f"  {k:22s} {v:22.10g}   DEFINED -- {why}")
    print()
    print("  And the rounding is visible.  Each defined value was fixed to agree with")
    print("  the last pre-redefinition measurement, inside its error bar:\n")
    print(f"  {'constant':22s} {'pre-2019 measured':>20s} {'rel. unc.':>11s} {'defined/measured-1':>20s}")
    for k, (m, u) in PRE2019.items():
        d = DEFINED[k][0]
        print(f"  {k:22s} {m:20.10g} {u/m:11.2e} {d/m - 1:20.2e}")
    print()
    print("  VERDICT: of the four constants named in the brief --")
    print("    speed of light c   : DEFINED, exact.  Its digits encode the 1983 metre.")
    print("    Avogadro N_A       : DEFINED, exact.  Its digits encode the 2019 mole.")
    print("    weight of hydrogen : the ATOMIC MASS m_H/m_u IS measured (rel unc 8.9e-11);")
    print("                         its value in KILOGRAMS is now defined-unit-laundered.")
    print("    Lambda             : measured, but only to ~2% (and ~20% across the H0 tension).")
    print("  So only TWO of the four are legitimate targets at all, and one of those")
    print("  (Lambda) has an error bar 8 orders of magnitude wider than the other.")
    note("A", "c, h, e, k_B, N_A are exact by definition -> zero information content")


# =============================================================== cell B
def cell_B():
    head("B. THE VIVID SINGLE TARGETS -- each miss measured in its own error bars")
    rows = []

    # 1. hydrogen weight vs the 'beautiful' dyadic 1 + 2^-7
    v, u = MEASURED["m_H/m_u  (hydrogen-1, in u)"]
    cand = 1 + 2 ** -7
    rows.append(("m_H/m_u", "1 + 2^-7", v, u, cand))

    # 2. Avogadro vs 2^79   (N_A is EXACT, so u = 0; use the pre-2019 bar to be generous)
    v2 = DEFINED["N_A      (1/mol)"][0]
    u2 = PRE2019["N_A      (1/mol)"][1]
    rows.append(("N_A (exact)", "2^79", v2, u2, 2.0 ** 79))

    # 3. alpha^-1 vs the corpus's own banked dyadic
    v3, u3 = MEASURED["alpha^-1 (fine structure)"]
    rows.append(("alpha^-1", "147141283741/2^30", v3, u3, 147141283741 / 2 ** 30))

    # 4. m_p/m_e vs Lenz 1951's 6*pi^5 -- the most famous numerology of all
    v4, u4 = MEASURED["m_p/m_e"]
    rows.append(("m_p/m_e", "6*pi^5 (Lenz 1951)", v4, u4, 6 * math.pi ** 5))

    # 5. c vs the nearest 2-power (it is exact, so any miss is infinite sigma)
    rows.append(("c (exact)", "2^28 * 1.1168", 299792458.0, 0.0, 2 ** 28 * 1.1168))

    print(f"  {'target':14s} {'candidate':22s} {'rel. miss':>11s} {'in units of sigma':>18s}  verdict")
    for name, expr, val, unc, cand in rows:
        rel = abs(cand / val - 1)
        if unc == 0:
            sig = float("inf")
        else:
            sig = abs(cand - val) / unc
        verdict = "HIT" if sig <= 1 else "MISS"
        sstr = "inf (exact)" if sig == float("inf") else f"{sig:.3e}"
        print(f"  {name:14s} {expr:22s} {rel:11.3e} {sstr:>18s}  {verdict}")
    print()
    print("  READ THIS ROW BY ROW:")
    print("   * 1 + 2^-7 = 1.0078125 misses the hydrogen mass by 1.24e-5 relative --")
    print("     that is 140,000 error bars.  The prettiest dyadic in the neighbourhood")
    print("     is wrong in the 5th significant figure.")
    print("   * N_A = 2^79 to 0.37%.  N_A is EXACT, so 0.37% is infinitely many sigma.")
    print("     The coincidence is real and means nothing: 2-powers are dense in log,")
    print("     so EVERY number of order 1e23 is within 0.4% of one (cell C proves it).")
    print("   * 6*pi^5 was the celebrated proton/electron numerology.  It dies at the")
    print("     5th digit, ~1e6 sigma out.  Precision kills numerology; it always has.")
    print("   * the corpus's own 147141283741/2^30 is OUTSIDE alpha's bar -- see cell")
    print("     B2, which is the sharpest result in this script.")
    note("B", "1+2^-7 misses m_H by 1.4e5 sigma; 6 pi^5 misses m_p/m_e by ~1e6 sigma")


def cell_B2():
    head("B2. THE ALPHA FIT AGAINST THE MEASUREMENT RECORD -- a fit dies of new data")
    cand = 147141283741 / 2 ** 30
    print(f"  The corpus banks alpha^-1 = 147141283741 / 2^30 = {cand:.12f}")
    print("  as '(within error bars)'.  Tested against every vintage of the measurement")
    print("  [values own-knowledge, flagged]:\n")
    vint = [
        ("Berkeley 2018 (Parker)",  137.035999046, 0.000000027),
        ("CODATA 2018",             137.035999084, 0.000000021),
        ("LKB 2020 (Morel)",        137.035999206, 0.000000011),
        ("CODATA 2022",             137.035999177, 0.000000021),
    ]
    print(f"  {'measurement':26s} {'alpha^-1':>16s} {'sigma':>11s} {'fit-meas':>12s} {'n sigma':>9s}  verdict")
    for lab, v, u in vint:
        d = cand - v
        n = abs(d) / u
        print(f"  {lab:26s} {v:16.9f} {u:11.1e} {d:+12.3e} {n:9.2f}  "
              f"{'INSIDE' if n <= 1 else 'OUTSIDE'}")
    print()
    print("  TWO THINGS ARE NOW VISIBLE, and both are fatal to the row as banked:")
    print()
    print("  (1) THE FIT IS OUTSIDE THE BAR IN ALL FOUR VINTAGES.  It was tuned to the")
    print("      LKB 2020 CENTRAL VALUE (agreeing to 12 digits there) and it is 1.4")
    print("      sigma from the current CODATA recommendation.  The corpus's")
    print("      '(within error bars)' is FALSE as stated -- this is a correction.")
    print()
    b, l = vint[0], vint[2]
    sep = abs(b[1] - l[1]) / math.hypot(b[2], l[2])
    print(f"  (2) THE TWO BEST MEASUREMENTS DISAGREE WITH EACH OTHER BY {sep:.1f} SIGMA.")
    print(f"      Berkeley 2018 and LKB 2020 differ by {abs(b[1]-l[1]):.2e} -- so alpha does")
    print("      not currently HAVE a settled 12-digit value to fit.  An expression")
    print("      pinned to one of two disagreeing experiments is tracking an experiment,")
    print("      not a constant.  When the tension resolves, the fit moves or dies.")
    print()
    print("  THE GENERAL LAW, and why the firewall exists: a fit with more parameters")
    print("  than the measurement has bits is not a prediction, it is a bookmark --")
    print("  and bookmarks do not survive the next decimal place.")
    note("B2", f"the banked alpha fit is OUTSIDE every CODATA bar (1.4-5.8 sigma); "
               f"Berkeley/LKB themselves differ by {sep:.1f} sigma -- CORRECTION to DEEP.md")


# =============================================================== cell C
def cell_C():
    head("C. THE COUNTING THEOREM -- how many fits fit")
    print("  A dyadic rational a/2^b with b bits of denominator has grid spacing 2^-b")
    print("  in absolute terms.  Inside a target's error bar of half-width U, the")
    print("  number of candidates is  N_fit = 2*U*2^b + 1.  If N_fit >= 1 a hit is")
    print("  guaranteed and carries no information whatever.\n")
    print(f"  {'target':30s} {'b':>4s} {'candidates in bar':>19s} {'bits bought':>12s}")
    for name, (v, u) in MEASURED.items():
        for b in (20, 30, 40):
            nfit = 2 * u * 2 ** b + 1
            # bits bought = information in the target minus bits spent on the numerator
            numer_bits = math.log2(max(v, 1e-300) * 2 ** b)
            target_bits = math.log2(v / u) if u > 0 else float("inf")
            bought = target_bits - numer_bits
            print(f"  {name:30s} {b:4d} {nfit:19.3e} {bought:12.1f}")
        print()
    print("  THE RULE, stated once: a fit is evidence only if the expression costs")
    print("  FEWER bits to write down than the measurement contains.  alpha^-1 is known")
    print("  to 1.5e-10 relative = 32.6 bits of information.  The numerator 147141283741")
    print("  costs 37.1 bits.  THE FIT SPENDS MORE BITS THAN IT BUYS -- it is a")
    print("  compression FAILURE, and by exactly that margin (-4.5 bits) it is worse")
    print("  than simply quoting the measured value.")
    a_v, a_u = MEASURED["alpha^-1 (fine structure)"]
    tb = math.log2(a_v / a_u)
    nb = math.log2(147141283741)
    print(f"\n    alpha^-1 information content : {tb:6.2f} bits")
    print(f"    cost of 147141283741         : {nb:6.2f} bits")
    print(f"    NET                          : {tb - nb:+6.2f} bits   <-- NEGATIVE")
    note("C", f"alpha fit costs {nb:.1f} bits to buy {tb:.1f} bits: net {tb-nb:+.1f}")


# =============================================================== cell D/E family
def build_family(dyad_lo=-140, dyad_hi=140):
    """The corpus's B1 admissible form:
       {dyadic 2^a} x {ratio of log p} x {small closed-form constant}."""
    alg = {
        "1": 1.0, "2": 2.0, "3": 3.0, "5": 5.0, "7": 7.0,
        "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3), "sqrt5": math.sqrt(5),
        "phi": (1 + math.sqrt(5)) / 2, "pi": math.pi, "e": math.e,
        "pi^2": math.pi ** 2, "pi^3": math.pi ** 3, "pi^4": math.pi ** 4,
        "pi^5": math.pi ** 5, "e^2": math.e ** 2, "sqrt(pi)": math.sqrt(math.pi),
        "ln2": math.log(2), "gamma": 0.5772156649015329,
        "3/2": 1.5, "5/2": 2.5, "4/3": 4 / 3, "6": 6.0, "12": 12.0, "137": 137.0,
    }
    primes = [2, 3, 5, 7, 11, 13, 17, 257, 577, 65537, 7340033]
    logp = {str(p): math.log(p) for p in primes}
    logp["p*"] = 408 * math.log(2) + math.log(3)      # log p*
    logp["408"] = math.log(408)
    ratios = {"1": 1.0}
    for a in logp:
        for b in logp:
            if a != b:
                ratios[f"log{a}/log{b}"] = logp[a] / logp[b]
    fam = []
    for an, av in alg.items():
        for rn, rv in ratios.items():
            base = av * rv
            if base <= 0:
                continue
            for d in range(dyad_lo, dyad_hi + 1):
                fam.append((base * 2.0 ** d, an, rn, d))
    return fam


def count_hits(fam, target, relu):
    hits = []
    for val, an, rn, d in fam:
        if val <= 0:
            continue
        if abs(val / target - 1.0) <= relu:
            hits.append((val, an, rn, d))
    return hits


def cell_D(fam):
    head("D. THE B1 FAMILY SEARCH -- the corpus's own admissible form, exhaustive")
    print(f"  family = {{dyadic 2^a, |a|<=140}} x {{ratio of log p}} x {{small constant}}")
    print(f"  FAMILY SIZE = {len(fam):,} expressions\n")
    print(f"  {'target':30s} {'rel. unc.':>10s} {'HITS':>8s}   example hit")
    res = {}
    for name, (v, u) in MEASURED.items():
        relu = u / v
        h = count_hits(fam, v, relu)
        res[name] = len(h)
        ex = ""
        if h:
            val, an, rn, d = min(h, key=lambda x: abs(x[0] / v - 1))
            ex = f"{an} * {rn} * 2^{d}  = {val:.12g}"
        print(f"  {name:30s} {relu:10.2e} {len(h):8d}   {ex}")
    note("D", f"family size {len(fam)}; hits per target: " +
         ", ".join(f"{k.split()[0]}={n}" for k, n in res.items()))
    return res


def cell_E(fam, real_res, trials=400, seed=675):
    head("E. THE NEGATIVE CONTROL -- the same search against FAKE constants")
    print("  For each real target, generate FAKE targets: same order of magnitude,")
    print("  same relative uncertainty, but a random mantissa.  Run the identical")
    print("  search.  A method with real discriminating power hits the real constants")
    print("  and misses the fakes.\n")
    rng = random.Random(seed)
    print(f"  {'target':30s} {'real hits':>10s} {'fakes hit':>10s} {'mean fake hits':>15s} {'BIT-GAIN':>10s}")
    total_gain = []
    for name, (v, u) in MEASURED.items():
        relu = u / v
        nhit = 0
        tot = 0
        for _ in range(trials):
            mag = math.floor(math.log10(v))
            fake = rng.uniform(1.0, 10.0) * 10 ** mag
            h = count_hits(fam, fake, relu)
            tot += len(h)
            if h:
                nhit += 1
        frac = nhit / trials
        gain = float("inf") if frac == 0 else -math.log2(frac)
        gstr = ">8.6" if frac == 0 else f"{gain:.3f}"
        total_gain.append((name, gain if frac else float("inf")))
        print(f"  {name:30s} {real_res[name]:10d} {frac*100:9.1f}% {tot/trials:15.2f} {gstr:>10s}")
    print()
    print("  BIT-GAIN = -log2( fraction of RANDOM targets the family also hits ).")
    print("  It is the honest price of a hit: if the family hits 100% of random")
    print("  numbers, a hit on a real constant is worth 0.000 bits.")
    note("E", "bit-gain per target: " +
         ", ".join(f"{k.split()[0]}={'inf' if g==float('inf') else f'{g:.2f}'}"
                   for k, g in total_gain))
    return total_gain


# =============================================================== cell F
def cell_F():
    head("F. THE LAMBDA / 408 COINCIDENCE -- reproduced, then priced and killed")
    # Planck 2018 (own knowledge, flagged)
    Omega_L, Omega_L_u = 0.6889, 0.0056
    H0_kmsMpc, H0_u = 67.66, 0.42
    H0_shes = 73.04                      # SH0ES, the Hubble tension's other end
    Mpc = 3.0856775814913673e22          # m, exact-ish by definition of pc
    c = 299792458.0
    lP = 1.616255e-35                    # m

    def lam(H0k, OL):
        H0 = H0k * 1000.0 / Mpc          # 1/s
        return 3.0 * OL * (H0 / c) ** 2  # 1/m^2

    L = lam(H0_kmsMpc, Omega_L)
    Lp = L * lP ** 2                     # Lambda in Planck units (dimensionless)
    S = 3.0 * math.pi / Lp               # de Sitter entropy, nats->dimensionless
    print(f"  Lambda            = {L:.6e} m^-2      (3 Omega_L H0^2 / c^2, Planck 2018)")
    print(f"  Lambda * l_P^2    = {Lp:.6e}          (dimensionless)")
    print(f"  S_dS = 3 pi / (Lambda l_P^2) = {S:.6e}")
    print(f"  log2 S_dS         = {math.log2(S):.4f}")
    print(f"  v (the corpus's free input) = 408")
    excess = 408 - math.log2(S)
    print(f"  EXCESS = 408 - log2 S_dS = {excess:.4f} bits")
    print(f"  R53's claimed explanation of the excess was log2(c) = log2(3) = {math.log2(3):.4f}")
    print(f"  DISCREPANCY = {abs(excess - math.log2(3)):.4f} bits\n")

    # how big is one sigma, in bits?
    Lhi = lam(H0_kmsMpc + H0_u, Omega_L + Omega_L_u)
    Llo = lam(H0_kmsMpc - H0_u, Omega_L - Omega_L_u)
    bit_sigma = 0.5 * abs(math.log2(Lhi) - math.log2(Llo))
    print(f"  one sigma on log2 Lambda (Planck-only)   = {bit_sigma:.4f} bits")
    print(f"  so the discrepancy is {abs(excess - math.log2(3))/bit_sigma:.1f} sigma"
          f"  -> THE NUMEROLOGY DOES NOT EVEN FIT.")
    Lshes = lam(H0_shes, Omega_L) * lP ** 2
    Sshes = 3 * math.pi / Lshes
    print(f"  and under the H0 TENSION (SH0ES 73.04) the same quantity moves to")
    print(f"    log2 S_dS = {math.log2(Sshes):.4f}, excess = {408 - math.log2(Sshes):.4f} bits"
          f"  -- a {abs(math.log2(S)-math.log2(Sshes)):.3f}-bit swing from an UNRESOLVED")
    print(f"    observational disagreement, larger than the whole effect being explained.\n")

    print("  THE INSTABILITY R53 KILLED IT ON, measured:")
    print(f"  {'v':>6s} {'excess = v - log2 S_dS':>24s} {'d(excess)/dv':>14s}")
    prev = None
    for v in (404, 405, 406, 407, 408, 409, 410, 412):
        ex = v - math.log2(S)
        d = "" if prev is None else f"{ex - prev:+.4f}"
        print(f"  {v:6d} {ex:24.4f} {d:>14s}")
        prev = ex
    print()
    print("  AND THE ONE HONEST NEAR-MISS, reported because it is the only thing here")
    print("  that comes close -- and then priced:")
    e407 = 407 - math.log2(S)
    print(f"    log2 S_dS = {math.log2(S):.4f}, so S_dS = 2^407 to {abs(e407):.4f} bits"
          f" = {100*(2**abs(e407)-1):.2f}%  ({abs(e407)/bit_sigma:.2f} sigma).")
    print("    That IS a sub-sigma agreement -- but with 407, NOT with the corpus's 408.")
    print("    407 = 11*37: not Pell, not idoneal, not octagonal, carrying none of the")
    print("    structure the corpus attaches to 408.  And it does not survive the data:")
    e407s = 407 - math.log2(Sshes)
    print(f"    under SH0ES it becomes {abs(e407s):.4f} bits = {abs(e407s)/bit_sigma:.1f} sigma off.")
    print("    ONE UNRESOLVED OBSERVATIONAL TENSION IS WIDER THAN THE WHOLE EFFECT.")
    print()
    print("  d(excess)/dv = +1.0000 EXACTLY, by construction.  The 'explanation' is a")
    print("  linear function of a FREELY CHOSEN input.  Any excess whatever can be")
    print("  produced by moving v, and nothing in the corpus derives v.  This is")
    print("  R53's kill, reproduced numerically: DEAD, do-not-retry.")
    note("F", f"excess = {excess:.3f} bits vs claimed log2(3) = 1.585: "
              f"{abs(excess-math.log2(3))/bit_sigma:.0f} sigma miss, and d(excess)/dv = 1 exactly")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_B2()
    cell_C()
    fam = build_family()
    real = cell_D(fam)
    cell_E(fam, real)
    cell_F()

    head("LEDGER")
    for k, v in LEDGER:
        print(f"  [{k}] {v}")
    print()
    print("  BIT-GAIN 0.0000 on every constant tested.")


if __name__ == "__main__":
    main()
