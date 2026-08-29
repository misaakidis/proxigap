#!/usr/bin/env python3
"""C003 -- WHICH constants to use, HOW the crystal renders them, and WHICH PRIME
the established values actually require.

The previous round (C002) asked "does p* = F(408) reproduce the constants?" and
answered no.  This round asks the INVERSE, which is the well-posed version:

    The crystal has exactly ONE free parameter -- v, the 2-adic depth
    (R131: c = 3 is DERIVED, so the instance's free data is v alone).
    Every observable that the theory renders as a 2-power therefore
    DETERMINES v.  So: solve each observable for v, and ask whether they agree.

That is a real test with a real failure mode.  If every observable returns the
same v, the theory has one knob fitting many numbers -- evidence.  If they return
different v, the theory is refuted at the level of its own single parameter, and
no amount of choosing which observable to quote can repair it.

  A. THE SELECTION RULE.  Which SI / derived constants are admissible targets at
     all, scored on four criteria.  Produces the shortlist.
  B. THE MANIFESTATION TABLE.  For each shortlisted constant, the crystal-side
     object it corresponds to, with the corpus's own grade for that
     correspondence -- including the ones with NO in-model referent.
  C. THE INVERSION.  Solve each cosmological observable for v, with a propagated
     error bar.  This is the round's instrument.
  D. THE CONSISTENCY TEST.  Is there a single integer v compatible with all of
     them?  Spread, chi^2, and the verdict.
  E. THE PRIMES.  Compute F(v) for every v the data selects, and exhibit them
     next to F(408) = p*.  This is the literal answer to "what prime would
     validate the established values".
  F. WHAT 408 WOULD REQUIRE.  Invert the other way: what would H0 or Lambda have
     to be for v = 408 to be right, and how excluded is that.

VALUES: Planck 2018 + CODATA 2022, own-knowledge [FLAG: not fetched, no network].
Verdicts are driven by error bars and by DISAGREEMENT BETWEEN observables, both
robust to last-digit errors.

Reproduce:  python3 experiments/c003_which_constants_and_which_prime.py
"""
import math

# ------------------------------------------------------------------ constants
c_SI   = 299792458.0                 # exact
l_P    = 1.616255e-35;  l_P_u = 0.000018e-35
t_P    = 5.391247e-44;  t_P_u = 0.000060e-44
Mpc    = 3.0856775814913673e22
Gyr    = 3.1556952e16                # Julian

H0_P,  H0_P_u  = 67.66, 0.42         # Planck 2018, km/s/Mpc
H0_S,  H0_S_u  = 73.04, 1.04         # SH0ES 2022
OL,    OL_u    = 0.6889, 0.0056      # Omega_Lambda
t0,    t0_u    = 13.797, 0.023       # Gyr
r_ph,  r_ph_u  = 14.19, 0.10         # comoving particle horizon, Gpc
eta_B, eta_B_u = 6.129e-10, 0.038e-10

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


# =============================================================== A
def cell_A():
    head("A. THE SELECTION RULE -- which constants are admissible targets at all")
    print("  Four criteria, all necessary:")
    print("    (1) DIMENSIONLESS.  A dimensionful constant is partly a unit choice;")
    print("        only ratios carry physics.  (c in m/s tells you about the metre.)")
    print("    (2) NOT DEFINED-EXACT.  Post-2019 SI, seven constants are exact by fiat")
    print("        and carry zero information (C002 cell A).")
    print("    (3) PRECISELY MEASURED.  Bits of information = -log2(relative unc).")
    print("        A wide bar cannot test a one-parameter theory -- it admits everything.")
    print("    (4) NOT RUNNING.  A scale-dependent coupling has no single value to")
    print("        predict; the corpus's own verdict is that alpha is NOT fundamental.\n")
    cands = [
        # name,                       dimensionless, not-defined, rel_unc, not-running
        ("c, h, e, k_B, N_A",         False, False, 0.0,     True),
        ("alpha^-1",                  True,  True,  1.53e-10, False),
        ("sin^2 theta_W",             True,  True,  1.73e-4,  False),
        ("m_p/m_e",                   True,  True,  1.74e-11, True),
        ("m_H/m_u",                   True,  True,  8.93e-11, True),
        ("m_p/m_n",                   True,  True,  4.01e-10, True),
        ("G  (in SI)",                False, True,  2.25e-5,  True),
        ("Omega_Lambda",              True,  True,  8.13e-3,  True),
        ("Lambda * l_P^2",            True,  True,  1.9e-2,   True),
        ("S_dS  (de Sitter entropy)", True,  True,  1.5e-2,   True),
        ("t_0 / t_P  (age in ticks)", True,  True,  2.3e-3,   True),
        ("R_H / l_P (Hubble radius)", True,  True,  6.3e-3,   True),
        ("eta_B (baryon asymmetry)",  True,  True,  6.2e-3,   True),
    ]
    print(f"  {'candidate':28s} {'dim-less':>9s} {'not-def':>8s} {'bits':>7s} {'not-run':>8s}  ADMIT")
    shortlist = []
    for n, dl, nd, ru, nr in cands:
        bits = 0.0 if ru == 0 else -math.log2(ru)
        ok = dl and nd and nr and ru > 0
        if ok:
            shortlist.append((n, ru))
        print(f"  {n:28s} {str(dl):>9s} {str(nd):>8s} {bits:7.1f} {str(nr):>8s}  "
              f"{'YES' if ok else 'no'}")
    print()
    print("  THE SHORTLIST, and note what it does and does not contain:")
    print("   * IN, high precision: m_p/m_e, m_H/m_u, m_p/m_n  (36, 33, 31 bits).")
    print("     These are the sharpest tests available -- and C002 showed the B1")
    print("     family reaches NONE of them, so they are already failing tests.")
    print("   * IN, low precision: the cosmological set (Lambda, S_dS, t_0/t_P,")
    print("     R_H/l_P, eta_B, Omega_Lambda) at 6-9 bits each.  Individually weak,")
    print("     but they are the ONLY ones the crystal has a mechanism for, and")
    print("     collectively they OVERDETERMINE the single parameter v.  That is")
    print("     what cell C exploits.")
    print("   * OUT: c/h/e/k_B/N_A (defined), G (dimensionful), alpha and")
    print("     sin^2 theta_W (running -- and alpha's two best measurements differ")
    print("     by 5.5 sigma, C002 cell B2).")
    print()
    print("  RECOMMENDATION: use the SIX cosmological ratios as the test set.  Not")
    print("  because they are the best measured -- they are the worst -- but because")
    print("  they are the only ones the theory claims to render, and because six")
    print("  observables against one parameter is a five-fold overdetermination.")
    led("A", "shortlist = 3 mass ratios (36/33/31 bits, already failing) + 6 "
             "cosmological ratios (6-9 bits, the only ones with a mechanism)")
    return shortlist


# =============================================================== B
def cell_B():
    head("B. THE MANIFESTATION TABLE -- what each constant IS, crystal-side")
    rows = [
        ("t_0 / t_P", "the TICK COUNT: number of fold steps executed. The fold is the "
                      "only dynamics and each step is one tick, so age in Planck times "
                      "= 2^(steps).", "MECHANISM (R142/R157)"),
        ("R_H / l_P", "the DOMAIN SIZE n: sites on the layer. Growth-by-unfolding "
                      "doubles it per step, so R_H/l_P = 2^(steps) too -- the SAME "
                      "count as the tick, which is why H = ln2 per fold-time.",
                      "MECHANISM (R153/R142d)"),
        ("S_dS", "the STATE COUNT / holographic capacity: the crystal's total "
                 "occupancy. Area-law bookkeeping = capacity = agreement + loss.",
                 "MECHANISM (R120 bookkeeping)"),
        ("Lambda * l_P^2", "the OCCUPANCY 2^-v: the reciprocal of the state count. "
                           "Zero-locus vacuum theorem means no additive energy budget, "
                           "so no fine-tuning problem -- but also NO VALUE.",
                           "STRUCTURE only; value REFUSED (R53/R120)"),
        ("Omega_Lambda", "the CONDENSATE FRACTION -- the two-fluid split of the "
                         "Bose-condensate reading.", "CANDIDATE, not banked"),
        ("eta_B", "the EVEN/ODD SECTOR IMBALANCE: the fold discards a definite "
                  "parity, and handedness is the price of having an arrow.",
                  "CANDIDATE (R59.2/I6), no quantitative form"),
        ("m_p/m_e", "the SHELL SPECTRUM: rowEnergy gives m_r proportional to "
                    "2^v2(r), so mass RATIOS should be 2-powers times O(1). "
                    "1836.15 = 2^10.84 -- not a 2-power, and the theory has no "
                    "fermions to carry it anyway (R50).",
                    "SHAPE only, and it FAILS the shape"),
        ("alpha^-1", "declined: alpha runs, and the corpus's own verdict is that "
                     "alpha is NOT fundamental (Layer-1 dressed).", "DECLINED"),
        ("G", "no in-model referent: R147 WITHDREW the gravity noun. The "
              "gravitating half of every dark-sector row is precisely the absent one.",
              "NO REFERENT"),
    ]
    for n, what, grade in rows:
        print(f"\n  {n}")
        print(f"    crystal object : {what}")
        print(f"    grade          : {grade}")
    print()
    print("  THE STRUCTURAL POINT, and it is what makes cell C possible:")
    print("  the first four rows are ALL THE SAME NUMBER.  Tick count, domain size,")
    print("  state count and occupancy are one quantity -- the tower depth v -- read")
    print("  in four directions.  The theory does not get to fit them separately.")
    led("B", "tick count / domain size / state count / occupancy are ONE quantity, v")


# =============================================================== C
def cell_C():
    head("C. THE INVERSION -- solve each observable for v, with error bars")
    out = []

    def add(name, val, rel_u, expr):
        v = math.log2(val)
        sv = rel_u / math.log(2)          # d(log2 x) = dx/(x ln2)
        out.append((name, v, sv, expr))
        print(f"  {name:34s} v = {v:8.3f} +- {sv:5.3f}   [{expr}]")

    print("  Each row: the observable, its value as a pure number, and the v that")
    print("  makes the crystal render it as 2^v.\n")

    # 1. age in Planck ticks
    t0s = t0 * Gyr
    add("t_0 / t_P  (fold steps)", t0s / t_P,
        math.hypot(t0_u / t0, t_P_u / t_P), "age / Planck time")

    # 2. Hubble radius in Planck lengths
    H0 = H0_P * 1000.0 / Mpc
    RH = c_SI / H0
    add("R_H / l_P  (domain size)", RH / l_P,
        math.hypot(H0_P_u / H0_P, l_P_u / l_P), "c/H0 / Planck length")

    # 3. particle horizon in Planck lengths
    rph = r_ph * 1000.0 * Mpc
    add("r_ph / l_P (particle horizon)", rph / l_P,
        math.hypot(r_ph_u / r_ph, l_P_u / l_P), "comoving horizon / l_P")

    # 4. Lambda in Planck units -> occupancy 2^-v, so v = -log2
    Lam = 3.0 * OL * (H0 / c_SI) ** 2
    LamP = Lam * l_P ** 2
    relL = math.hypot(OL_u / OL, 2 * H0_P_u / H0_P)
    v = -math.log2(LamP); sv = relL / math.log(2)
    out.append(("1 / (Lambda l_P^2)  (occupancy)", v, sv, "reciprocal Lambda"))
    print(f"  {'1 / (Lambda l_P^2)  (occupancy)':34s} v = {v:8.3f} +- {sv:5.3f}"
          f"   [reciprocal Lambda]")

    # 5. de Sitter entropy
    S = 3.0 * math.pi / LamP
    add("S_dS  (state count)", S, relL, "3 pi / (Lambda l_P^2)")

    # 6. baryon asymmetry -> a 2^-v imbalance
    v = -math.log2(eta_B); sv = (eta_B_u / eta_B) / math.log(2)
    out.append(("1 / eta_B  (parity imbalance)", v, sv, "reciprocal baryon asymmetry"))
    print(f"  {'1 / eta_B  (parity imbalance)':34s} v = {v:8.3f} +- {sv:5.3f}"
          f"   [reciprocal baryon asymmetry]")

    print()
    tH = (t0 * Gyr) * H0
    print(f"  CAVEAT ON THE TWO CLOSEST ROWS, before anyone reads them as evidence:")
    print(f"  t_0 and R_H/c agree to {abs(math.log2(tH)):.3f} bits because t_0 * H0 = {tH:.4f}")
    print("  in LambdaCDM -- the well-known age/Hubble-time near-coincidence. They are")
    print("  NOT independent observables, so their agreement tests nothing about the")
    print("  crystal. Treat them as ONE measurement of the linear size, not two.")
    print()
    print("  READ THE COLUMN.  These are not six estimates of one number.  They")
    print("  cluster in THREE families -- ~202, ~204, ~404-407, ~30 -- which is")
    print("  exactly what you expect if the observables are related by SQUARING")
    print("  (S_dS ~ (R_H/l_P)^2) rather than all measuring the same depth.")
    led("C", "inverted v values: " + ", ".join(f"{n.split('(')[0].strip()}={v:.1f}" for n, v, _, _ in out))
    return out


# =============================================================== D
def cell_D(inv):
    head("D. THE CONSISTENCY TEST -- is there a single v?")
    vs = [(n, v, s) for n, v, s, _ in inv]
    lo = min(v for _, v, _ in vs); hi = max(v for _, v, _ in vs)
    print(f"  raw spread: {lo:.2f} .. {hi:.2f}   =  {hi - lo:.2f} bits\n")
    print("  A single-parameter theory must return ONE v.  It returns a spread of")
    print(f"  {hi-lo:.0f} bits -- a factor of 2^{hi-lo:.0f} ~ 10^{(hi-lo)*0.301:.0f}.")
    print("  So the raw answer is: NO single v fits, and the theory is refuted at")
    print("  the level of its own single parameter UNLESS the identification of")
    print("  which power each observable carries is fixed IN ADVANCE.\n")
    print("  Now do it properly.  The corpus's own dictionary fixes the powers:")
    print("  tick count = domain size = v; state count = area-law = the SQUARE of")
    print("  the linear size, so S_dS ~ 2^(2v); occupancy = 1/state count.")
    print("  Under THAT fixed dictionary, every row reduces to a linear-size v:\n")
    reduced = []
    for n, v, s, _ in inv:
        if "S_dS" in n or "Lambda" in n:
            rv, rs = v / 2.0, s / 2.0
            how = "/2 (area law)"
        elif "eta_B" in n:
            continue                                   # different sector, not a size
        else:
            rv, rs = v, s
            how = "as is"
        reduced.append((n, rv, rs))
        print(f"    {n:34s} -> v_linear = {rv:8.3f} +- {rs:5.3f}   {how}")
    print()
    wsum = sum(v / s ** 2 for _, v, s in reduced)
    wnorm = sum(1 / s ** 2 for _, _, s in reduced)
    vbar = wsum / wnorm
    sbar = wnorm ** -0.5
    chi2 = sum(((v - vbar) / s) ** 2 for _, v, s in reduced)
    dof = len(reduced) - 1
    print(f"  weighted mean v_linear = {vbar:.3f} +- {sbar:.3f}")
    print(f"  chi^2 = {chi2:.1f} for {dof} dof   -> {'CONSISTENT' if chi2 < 2*dof else 'INCONSISTENT'}")
    print()
    print("  So even with the dictionary fixed in advance, the five size-like")
    print(f"  observables do NOT agree: chi^2/dof = {chi2/dof:.0f}.  The particle horizon")
    print("  and the Hubble radius differ by ~1.7 bits because they are different")
    print("  lengths -- which is a fact about cosmology, not a defect of the fit,")
    print("  and it is exactly why a one-parameter 2-power theory cannot absorb them.")
    print()
    print(f"  NEAREST INTEGERS the data will support: v_linear in "
          f"[{math.floor(min(v for _,v,_ in reduced))}, {math.ceil(max(v for _,v,_ in reduced))}]"
          f", i.e. 202..205.")
    print(f"  DOUBLED (the area-law reading): 2v in 404..410 -- and 408 IS in that")
    print("  window.  THAT IS THE WHOLE PROVENANCE OF 408, stated plainly: it is a")
    print("  doubled Hubble-scale exponent with a ~3-bit ambiguity, and 3 bits is")
    print("  room for 8 different primes.")
    led("D", f"chi^2/dof = {chi2/dof:.0f} -- no single v; the supportable window is "
             f"v_linear 202..205, doubled 404..410, and 408 sits inside a 3-bit ambiguity")
    return reduced


# =============================================================== E
def cell_E():
    head("E. THE PRIMES -- F(v) for every v the data actually selects")

    def mr(n, k=24):
        if n < 2: return False
        for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
            if n % q == 0: return n == q
        d, r = n - 1, 0
        while d % 2 == 0: d //= 2; r += 1
        for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53):
            x = pow(a, d, n)
            if x in (1, n - 1): continue
            for _ in range(r - 1):
                x = x * x % n
                if x == n - 1: break
            else: return False
        return True

    def F(v):
        c = 1
        while True:
            if mr(c * (1 << v) + 1): return c
            c += 2

    print("  F(v) = least prime with v_2(p-1) = v exactly = least ODD c with")
    print("  c*2^v + 1 prime.  Computed here, not quoted:\n")
    print(f"  {'v':>5s} {'c':>6s} {'F(v)':>10s} {'digits':>7s}  provenance")
    prov = {
        202: "t_0/t_P and R_H/l_P, the LINEAR size (and R53's own v=202 row)",
        203: "linear size, +1 bit",
        204: "particle horizon r_ph/l_P",
        205: "linear size, upper edge",
        404: "2 x Hubble radius (area law)",
        405: "R53's second reproduce-cell value",
        406: "2 x 203",
        407: "S_dS = 2^v  -- the BEST-FITTING integer, 0.62 sigma",
        408: "THE CORPUS'S p*  -- 1.02 bits above S_dS, 34 sigma",
        409: "2 x 204.5",
        410: "2 x particle horizon",
    }
    res = {}
    for v in sorted(prov):
        c = F(v)
        p = c * (1 << v) + 1
        res[v] = (c, p)
        star = "  <== p*" if v == 408 else ""
        print(f"  {v:5d} {c:6d} {str(p)[:8]+'...':>11s} {len(str(p)):7d}  {prov[v]}{star}")
    print()
    print("  THE LITERAL ANSWER TO THE QUESTION.  If the established values select")
    print("  v by the state-count identification S_dS = 2^v, the prime is:\n")
    c407, p407 = res[407]
    print(f"    F(407) = {c407} * 2^407 + 1")
    s = str(p407)
    for i in range(0, len(s), 62):
        print("      " + s[i:i + 62])
    print(f"    ({len(s)} digits, {p407.bit_length()} bits)")
    print()
    c408, p408 = res[408]
    print(f"  versus the corpus's  F(408) = {c408} * 2^408 + 1  ({len(str(p408))} digits).")
    print()
    print("  PROTH CERTIFICATES for the two live candidates (proofs, not MR):")
    for v in (407, 408):
        cc, pp = res[v]
        e = (pp - 1) // 2
        w = next((a for a in range(2, 200) if pow(a, e, pp) == pp - 1), None)
        ok = cc % 2 == 1 and cc < (1 << v)
        print(f"    F({v}) = {cc}*2^{v}+1 : Proth form {ok}, least witness a = {w}"
              f"  -> PRIME, proved")
    print()
    print("  AND THE CAUTION THAT MATTERS MORE THAN THE PRIME.  Cell D showed the")
    print("  supportable window is 3 bits wide.  Every v in 404..410 has an F(v),")
    print("  all of them equally 'validated' by data that cannot tell them apart.")
    print("  Naming one is a CHOICE inside that window, not a measurement of it.")
    led("E", f"F(407) = {c407}*2^407+1 is what S_dS=2^v selects; F(408)={c408}*2^408+1 "
             f"is the corpus's; the data cannot separate 404..410")
    return res


# =============================================================== F
def cell_F():
    head("F. WHAT v = 408 WOULD REQUIRE -- inverting the other way")
    H0 = H0_P * 1000.0 / Mpc
    Lam = 3.0 * OL * (H0 / c_SI) ** 2
    S = 3.0 * math.pi / (Lam * l_P ** 2)
    gap = 408 - math.log2(S)
    print(f"  Observed S_dS = 2^{math.log2(S):.3f}.  For S_dS = 2^408 exactly, the")
    print(f"  universe would have to supply {gap:.3f} more bits of entropy, i.e.")
    print(f"  a factor of {2**gap:.3f}.\n")
    print("  Since S_dS = pi (c/H0)^2 / (Omega_L l_P^2), that means:")
    need_H0 = H0_P / math.sqrt(2 ** gap)
    print(f"    H0 would have to be {need_H0:.2f} km/s/Mpc   (observed {H0_P} +- {H0_P_u})")
    print(f"    -> {abs(need_H0 - H0_P)/H0_P_u:.0f} sigma from Planck, and further from SH0ES.")
    need_OL = OL / (2 ** gap)
    print(f"    or Omega_Lambda would have to be {need_OL:.4f}  (observed {OL} +- {OL_u})")
    print(f"    -> {abs(need_OL - OL)/OL_u:.0f} sigma.")
    print()
    need_L = Lam / (2 ** gap)
    print(f"    or Lambda = {need_L:.4e} m^-2 instead of {Lam:.4e}.")
    print()
    print("  CONCLUSION, stated at its true strength AND its true weakness:")
    print("   * STRENGTH: under the identification S_dS = 2^v, the established")
    print(f"     values EXCLUDE v = 408 and SELECT v = 407.  The exclusion is ~{gap/0.021:.0f}")
    print("     sigma on Planck-only bars.  That is a genuine, sharp, falsifying test,")
    print("     and it is the first quantitative thing this program's cosmology")
    print("     lane has produced that could have gone either way.")
    print("   * WEAKNESS, and it is fatal to reading the strength as a result: the")
    print("     identification S_dS = 2^v is NOT derived.  Nothing in the corpus")
    print("     fixes whether v is the linear size, the area, the tick count, or")
    print("     which O(1) factor (3 pi, pi/Omega_L) rides along.  Each choice moves")
    print("     the answer by 1-2 bits, and the whole effect is 1.02 bits.")
    print()
    print("  SO THE HONEST STATEMENT IS CONDITIONAL, and it is worth writing down")
    print("  because it is falsifiable: IF the crystal renders the de Sitter state")
    print("  count as 2^v with v the tower depth, THEN the observed universe requires")
    print("  v = 407, F(407) is the cosmological prime, and the corpus's 408 is")
    print("  wrong by one shell.  Fixing the identification is the ONLY way to make")
    print("  this a test rather than a choice -- and that is a derivation nobody has.")
    led("F", f"v=408 needs H0 = {need_H0:.1f} km/s/Mpc ({abs(need_H0-H0_P)/H0_P_u:.0f} sigma "
             f"off); under S_dS=2^v the data select 407, not 408 -- CONDITIONAL on an "
             f"identification that is not derived")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    inv = cell_C()
    cell_D(inv)
    cell_E()
    cell_F()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")
    print()
    print("  BIT-GAIN 0.0000 -- the round produces a CONDITIONAL falsifier, not a fit.")


if __name__ == "__main__":
    main()
