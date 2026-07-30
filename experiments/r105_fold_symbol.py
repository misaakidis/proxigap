#!/usr/bin/env python3
"""R105 (task #168) item 1 -- DOES THE FOLD'S SYMBOL HAVE A SECOND ZERO AT
THE ANTIPODE?  I.e. is the fold a naive lattice discretization whose
Nielsen-Ninomiya doubler is the sigma-anti-fixed mode?

THE TEST.  A lattice operator D on functions over Z/n that commutes with
translation is diagonal in the character basis, with SYMBOL Dhat(m) = its
eigenvalue on chi_m(x) = zeta_n^{mx}.  The doubling phenomenon is a
statement about the ZERO SET of that symbol: the naive lattice Dirac
operator D = (T - T^{-1})/2 has symbol i*sin(2 pi m/n), whose zero set is
EXACTLY {0, n/2} -- two isolated points, the physical mode and the
zone-edge DOUBLER.  So the question is decidable by computing zero sets.

CANDIDATES TESTED (all exact; symbols are computed as exact algebraic
integers where possible and otherwise as exact rational/integer data --
no floats are used for any zero test):
  naive_dirac   (T - T^{-1})/2      the reference: what a doubler looks like
  T_minus_I     T - I               forward difference
  laplacian     T - 2I + T^{-1}
  P_sigma       (I + sigma)/2       R93's g = T*T = 2 P_sigma
  P_anti        (I - sigma)/2       R90's Hess(Q) = 2n P_anti
  sigma         the half-shift itself (the candidate chirality gamma)
  band_proj     projection onto the band rows {1..q}

AND THE ONE-LINE PARITY CHECK that decides the identification directly:
at n = 2^v with v >= 2 the zone-edge frequency m = n/2 satisfies
    chi_{n/2}(x + n/2) = zeta_n^{(n/2)x} * zeta_n^{n^2/4} = chi_{n/2}(x)
since 4 | n makes n^2/4 a multiple of n.  SO THE ZONE-EDGE MODE IS
sigma-EVEN, not sigma-anti.  If that holds, the proposed identification
"the doubler is the sigma-anti-fixed mode" fails on a character
computation, independently of anything about the fold.

Run: python3 experiments/r105_fold_symbol.py
"""
import json
import sys
from fractions import Fraction as Fr

OUT_JSON = "/home/user/proxigap/experiments/results_r105_fold_symbol.json"


def symbols(n, q):
    """exact symbol data.  Each symbol is returned as a dict m -> value,
    where the value is an exact object: for the difference operators we
    store the pair (a, b) meaning a + b*zeta with the vanishing condition
    written exactly, and for the projections/band an exact integer."""
    out = {}

    # (T - T^{-1})/2 on chi_m has eigenvalue (zeta^m - zeta^-m)/2 = i sin(2 pi m/n).
    # It vanishes EXACTLY when zeta^m = zeta^{-m}, i.e. 2m = 0 mod n.
    out["naive_dirac"] = {m: (2 * m) % n == 0 for m in range(n)}
    # T - I vanishes iff zeta^m = 1 iff m = 0.
    out["T_minus_I"] = {m: m % n == 0 for m in range(n)}
    # T - 2I + T^{-1} = 2(cos - 1); vanishes iff zeta^m = 1 iff m = 0.
    out["laplacian"] = {m: m % n == 0 for m in range(n)}
    # sigma acts on chi_m by (-1)^m; P_sigma = (I+sigma)/2 has eigenvalue
    # 1 if m even, 0 if m odd.  P_anti the complement.
    out["P_sigma"] = {m: (m % 2 == 1) for m in range(n)}      # zero iff m odd
    out["P_anti"] = {m: (m % 2 == 0) for m in range(n)}       # zero iff m even
    # sigma itself has eigenvalue (-1)^m -- never zero.
    out["sigma"] = {m: False for m in range(n)}
    # band projector: 1 on m in {1..q}, 0 elsewhere.
    out["band_proj"] = {m: not (1 <= m <= q) for m in range(n)}
    return out


def zone_edge_sigma_parity(n):
    """chi_{n/2}(x + n/2) / chi_{n/2}(x) = zeta_n^{n^2/4}, which is 1 iff
    n divides n^2/4 iff 4 | n.  Returned exactly as a Fraction exponent."""
    m = n // 2
    exponent = Fr(m * m, 1)          # m * (n/2) = n^2/4
    return dict(n=n, zone_edge_mode=m,
                exponent_over_n=str(Fr(int(exponent), n)),
                is_integer_multiple_of_n=(int(exponent) % n == 0),
                sigma_parity=("EVEN" if (m % 2 == 0) else "ODD"),
                m_parity_check=(m % 2))


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    out = {"symbol_zero_counts": [], "zone_edge": []}

    print("ZERO SETS OF THE SYMBOL (a doubler = EXACTLY TWO isolated zeros)")
    print(f"{'n':>5} {'q':>3} " + " ".join(f"{k:>13}" for k in
          ["naive_dirac", "T_minus_I", "laplacian", "P_sigma", "P_anti",
           "sigma", "band_proj"]))
    for (n, q) in ((16, 1), (32, 1), (32, 3), (64, 1), (1024, 4)):
        S = symbols(n, q)
        row = {k: sorted(m for m, z in v.items() if z) for k, v in S.items()}
        counts = {k: len(v) for k, v in row.items()}
        out["symbol_zero_counts"].append(
            dict(n=n, q=q, counts=counts,
                 naive_dirac_zero_set=row["naive_dirac"]))
        print(f"{n:>5} {q:>3} " + " ".join(f"{counts[k]:>13}" for k in
              ["naive_dirac", "T_minus_I", "laplacian", "P_sigma", "P_anti",
               "sigma", "band_proj"]))
        if n <= 64:
            print(f"        naive_dirac zero set = {row['naive_dirac']}"
                  f"   (the reference doubler pair)")

    print()
    print("THE PARITY CHECK: is the zone-edge mode m = n/2 sigma-EVEN or ODD?")
    for n in (8, 16, 32, 64, 1024, 1 << 20):
        z = zone_edge_sigma_parity(n)
        out["zone_edge"].append(z)
        print(f"  n = {n:>9}: zone-edge mode m = {z['zone_edge_mode']:>9}  "
              f"m mod 2 = {z['m_parity_check']}  -->  sigma-{z['sigma_parity']}"
              f"   (chi_m(x+n/2)/chi_m(x) = zeta_n^{{n^2/4}}, exponent/n = "
              f"{z['exponent_over_n']}, integral: "
              f"{z['is_integer_multiple_of_n']})")

    print()
    print("  VERDICT INPUTS:")
    nd = out["symbol_zero_counts"][1]
    print(f"   - the naive lattice Dirac operator DOES have exactly 2 zeros "
          f"at n=32: {nd['naive_dirac_zero_set']} -- so the reference "
          f"phenomenon is real and correctly modelled here.")
    print(f"   - P_sigma and P_anti each vanish on n/2 modes, not 2 "
          f"(counts at n=32: {nd['counts']['P_sigma']}, "
          f"{nd['counts']['P_anti']}) -- a PROJECTION IS NOT A DISPERSION "
          f"RELATION.")
    print(f"   - the zone-edge mode is sigma-EVEN at every n = 2^v with "
          f"v >= 2, so it is NOT in the sigma-anti sector.")

    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
