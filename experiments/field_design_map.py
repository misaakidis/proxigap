#!/usr/bin/env python3
"""field_design_map.py -- coverage / phase / field-design map for the
deployment-facing field-design deliverable (2026-07-21, ledger note).

Computes, from the PROMOTED norm-per-rung [THM] (audit_norm_per_rung_PROMOTED.md)
and the m-lens (positivity_fourth_class_and_m_lens.md sec 2):

  gamma_J(rho)   = sqrt(rho) - rho           Johnson gap-to-capacity (top of the
                                             past-Johnson OPEN window)
  gamma*_full    = (1 + log2 n) / (2 log2 p)  norm-per-rung phase boundary,
                                             full-m-uniform (K = n)
  gamma*(m-lens) = (2 + log2 min(m,n-m)) / (2 log2 p)   low-weight-resolved
  gamma_sat      = H(mu)/log2 p               saturation floor (FALSE below; mu=1/2)
  gamma_c        = H(mu)/(2 log2 n)           condensate/KKH floor (FALSE below)

Map per (field, n, rho), mu = 1/2 worst case:
  BROKEN   gamma < max(gamma_sat, gamma_c)          (provably false / list too big)
  OPEN     max(floor) < gamma < gamma*_full         (the conjectural entropy core)
  PROVED*  gamma*_full < gamma < gamma_J             (norm-per-rung: Lambda=Lambda0)
  PROVED-J gamma > gamma_J                            (classical Johnson)

Plus: candidate-prime search (Proth c*2^k+1) and the security-bit ledger
propagation at covered Goldilocks cells.

No external deps beyond sympy (isprime) for the prime search; the coverage math
is pure float. Run: python3 experiments/field_design_map.py
"""

from math import log2, comb

try:
    from sympy import isprime, nextprime
    HAVE_SYMPY = True
except Exception:
    HAVE_SYMPY = False


def H(mu):
    if mu <= 0 or mu >= 1:
        return 0.0
    return -mu * log2(mu) - (1 - mu) * log2(1 - mu)


def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def gamma_J(rho):
    return rho ** 0.5 - rho


def gamma_star_full(log2n, log2p):
    return (1 + log2n) / (2 * log2p)


def gamma_star_mlens(minw, log2p):
    return (2 + log2(minw)) / (2 * log2p)


def gamma_sat(log2p, mu=0.5):
    return H(mu) / log2p


def gamma_cond(log2n, mu=0.5):
    return H(mu) / (2 * log2n)


FIELDS = {
    "BabyBear   (15*2^27+1)": (2**31 - 2**27 + 1,),
    "KoalaBear  (2^31-2^24+1)": (2**31 - 2**24 + 1,),
    "M31/circle (2^31-1)": (2**31 - 1,),
    "Goldilocks (2^64-2^32+1)": (2**64 - 2**32 + 1,),
}


def print_field_facts():
    print("=" * 78)
    print("FIELD FACTS (verified at source: eprint 2026/1371, Plonky3, Stwo)")
    print("=" * 78)
    print(f"{'field':<26}{'log2 p':>8}{'v2(p-1)':>9}{'max dom':>9}")
    for name, (p,) in FIELDS.items():
        print(f"{name:<26}{log2(p):>8.2f}{v2(p-1):>9}{'2^'+str(v2(p-1)):>9}")
    print()


def coverage_table(rhos=(0.5, 0.25, 0.125), ns=(16, 20, 24)):
    print("=" * 78)
    print("PROVED / OPEN / BROKEN MAP  (mu=1/2 worst case; strips in gamma = "
          "gap-to-capacity)")
    print("  BROKEN  gamma < floor=max(gamma_sat,gamma_c)   [provably false]")
    print("  PROVED* gamma* < gamma < gamma_J   [norm-per-rung THM: Lambda=Lambda0]")
    print("  gamma* = (1+log2 n)/(2 log2 p),  gamma_J = sqrt(rho)-rho")
    print("=" * 78)
    hdr = (f"{'field':<26}{'n':>5}{'rho':>6}{'gJ':>7}{'g*full':>8}"
           f"{'floor':>7}{'PROVED* strip':>18}{'dom?':>5}")
    for name, (p,) in FIELDS.items():
        print(name)
        print(hdr)
        lp = log2(p)
        for log2n in ns:
            for rho in rhos:
                gJ = gamma_J(rho)
                gs = gamma_star_full(log2n, lp)
                floor = max(gamma_sat(lp), gamma_cond(log2n))
                dom = "yes" if v2(p - 1) >= log2n else "NO"
                if gs < gJ:
                    strip = f"({gs:.3f},{gJ:.3f})"
                else:
                    strip = "EMPTY"
                print(f"{'':<26}{'2^'+str(log2n):>5}{rho:>6.3f}{gJ:>7.3f}"
                      f"{gs:>8.3f}{floor:>7.3f}{strip:>18}{dom:>5}")
        print()


def mlens_table(ns=(16, 20, 24)):
    print("=" * 78)
    print("m-LENS: min-weight-resolved coverage gamma*(m)=(2+log2 min(m,n-m))/"
          "(2 log2 p)")
    print("  (a covered strip means the theorem proves Lambda=Lambda0 for that "
          "min-weight sector)")
    print("=" * 78)
    for name, (p,) in FIELDS.items():
        lp = log2(p)
        print(f"{name}   (Johnson top = {gamma_J(0.5):.3f} at rho=1/2)")
        print(f"{'n':>6}{'mw<=4':>16}{'mw<=2^10':>16}{'mw=n/2 (full)':>16}")
        for log2n in ns:
            gJ = gamma_J(0.5)
            def strip(minw):
                g = gamma_star_mlens(minw, lp)
                return f"({g:.3f},{gJ:.3f})" if g < gJ else "empty"
            print(f"{'2^'+str(log2n):>6}{strip(4):>16}{strip(2**10):>16}"
                  f"{strip(2**(log2n-1)):>16}")
        print()


def prime_search():
    print("=" * 78)
    print("CANDIDATE PRIME SEARCH (Proth c*2^k+1, low Hamming c, high 2-adicity)")
    print("=" * 78)
    if not HAVE_SYMPY:
        print("  [sympy unavailable -- candidate primes hard-coded from prior run]")
        hard = {
            "~2^48 window-optimum": (135 * 2**41 + 1, 41),
            "~2^128 native-batching": (5 * 2**125 + 1, 125),
        }
        for label, (p, k) in hard.items():
            print(f"  {label}: p = {p} = c*2^{k}+1, log2 p={log2(p):.2f}, "
                  f"v2(p-1)={v2(p-1)}")
        return {}
    found = {}
    # (a) window-optimum ~2^40-2^50 with v2>=24 (support n up to 2^24)
    print("(a) window-optimum band ~2^40-2^50, v2(p-1)>=24  [c*2^k+1]:")
    for target_k in (40, 41, 44, 48):
        for c in range(1, 4000):
            p = c * 2**target_k + 1
            if log2(p) > target_k + 12:
                break
            if isprime(p) and v2(p - 1) >= 24:
                ham = bin(c).count("1")
                print(f"    p = {c}*2^{target_k}+1 = {p}  log2p={log2(p):.2f}"
                      f"  v2={v2(p-1)}  ham(c)={ham}")
                found.setdefault("window", []).append(p)
                break
    # (c) native ~2^128 batching prime, v2>=32
    print("(c) native ~2^128 batching field, v2(p-1)>=32  [c*2^k+1]:")
    for target_k in (120, 124, 125, 96):
        for c in range(1, 8000):
            p = c * 2**target_k + 1
            if log2(p) > target_k + 14:
                break
            if isprime(p) and v2(p - 1) >= 32:
                ham = bin(c).count("1")
                print(f"    p = {c}*2^{target_k}+1 = {p}")
                print(f"        log2p={log2(p):.2f}  v2={v2(p-1)}  ham(c)={ham}")
                found.setdefault("batch", []).append(p)
                break
    print()
    return found


def coverage_for_p(p, label, ns=(16, 20, 24), rhos=(0.5, 0.25, 0.125)):
    lp = log2(p)
    print(f"  {label}  (log2 p={lp:.2f}, v2={v2(p-1)})")
    for log2n in ns:
        row = []
        for rho in rhos:
            gJ = gamma_J(rho)
            gs = gamma_star_full(log2n, lp)
            floor = max(gamma_sat(lp), gamma_cond(log2n))
            if gs < gJ:
                row.append(f"rho={rho:.3f}:({gs:.3f},{gJ:.3f})")
            else:
                row.append(f"rho={rho:.3f}:EMPTY")
        print(f"    n=2^{log2n}: " + "  ".join(row))
    print()


def ledger_propagation():
    """Security-bit delta at covered Goldilocks cells.

    Model (FRI_TRANSFER.md sec 1): security bits lambda = t*B(delta) - log2 Lambda,
    B(delta)=log2(1/(1-delta)). Johnson-only accounting can only deploy at
    delta_J = 1-sqrt(rho) (gamma=gamma_J). The norm-per-rung THM proves
    Lambda_max = Lambda0 = C(B, m/d0) at the covered radius delta* = 1-rho-gamma*
    (gamma=gamma*, LARGER radius), where B=n/d0, d0 = least 2-power > w, w=gamma* n.

    Reports, per covered Goldilocks cell at rho=1/2:
      - delta_J, delta*  (proved radii)
      - B_J, B*          (bits/query)
      - log2 Lambda0     (condensate list, subtracted once)
      - queries for lambda=100 at each; query reduction
      - extra bits at fixed t (Johnson query count)

    CAVEAT (stated in note): this is the LIST-SIZE-side accounting. Using delta*
    in FRI soundness also needs the correlated-agreement / proximity-gap statement
    at delta* (the list -> gap direction), which the campaign supports via the
    fold-destroys-condensate mechanism [DERIV] but does not fully prove. The
    numbers are therefore what proved-past-Johnson list size BUYS conditional on
    that transfer -- the campaign's first deployed-parameter delta.
    """
    print("=" * 78)
    print("LEDGER PROPAGATION at covered Goldilocks cells (rho=1/2, lambda=100)")
    print("  Lambda_max = Lambda0 = C(n/d0, m/d0) at delta*=1-rho-gamma*")
    print("  (CONDITIONAL on the list->proximity-gap transfer; see note caveat)")
    print("=" * 78)
    p = 2**64 - 2**32 + 1
    lp = log2(p)
    rho = 0.5
    lam = 100.0
    gJ = gamma_J(rho)
    dJ = 1 - (rho ** 0.5)               # Johnson radius
    BJ = log2(1 / (1 - dJ))
    tJ = lam / BJ
    print(f"Johnson baseline: delta_J={dJ:.4f}  B_J={BJ:.4f}  "
          f"t_J(100 bits)={tJ:.0f} queries")
    print()
    hdr = (f"{'n':>6}{'gamma*':>8}{'delta*':>8}{'B*':>7}{'d0':>7}{'B=n/d0':>8}"
           f"{'log2 L0':>9}{'t* @100':>9}{'dq':>6}{'+bits@tJ':>9}")
    print(hdr)
    for log2n in (12, 14, 16, 18, 20, 22, 24):
        n = 2**log2n
        gs = gamma_star_full(log2n, lp)
        if gs >= gJ:
            print(f"{'2^'+str(log2n):>6}  gamma*={gs:.3f} >= gamma_J -> EMPTY (no coverage)")
            continue
        dstar = 1 - rho - gs               # proved radius
        Bstar = log2(1 / (1 - dstar))
        w = gs * n
        d0 = 1
        while d0 <= w:
            d0 *= 2                         # least 2-power > w
        Bblk = n // d0                      # block count
        m = int((1 - dstar) * n)            # agreement
        # Lambda0 = C(B, floor(B/2)) upper bound (char-0 value); use m/d0 if d0|m
        r = m // d0
        r = min(r, Bblk)
        L0 = comb(Bblk, min(r, Bblk - r)) if Bblk > 0 else 1
        L0 = max(L0, 1)
        log2L0 = log2(L0)
        tstar = (lam + log2L0) / Bstar
        dq = tJ - tstar
        extra_bits = tJ * Bstar - log2L0 - lam   # extra bits at fixed t=tJ
        print(f"{'2^'+str(log2n):>6}{gs:>8.3f}{dstar:>8.4f}{Bstar:>7.4f}"
              f"{d0:>7}{Bblk:>8}{log2L0:>9.2f}{tstar:>9.0f}{dq:>6.0f}"
              f"{extra_bits:>9.1f}")
    print()
    print("  dq   = queries saved vs Johnson at 100-bit target (proved, not conjectured)")
    print("  +bits@tJ = extra proved security bits if you keep Johnson's query count")
    print()


if __name__ == "__main__":
    print_field_facts()
    coverage_table()
    mlens_table()
    found = prime_search()
    if found:
        print("=" * 78)
        print("COVERAGE OF THE PROPOSED CANDIDATES (norm-per-rung strip, rho in "
              "{1/2,1/4,1/8})")
        print("=" * 78)
        for p in found.get("window", []):
            coverage_for_p(p, f"window-optimum p~2^{log2(p):.0f}")
        for p in found.get("batch", []):
            coverage_for_p(p, f"native-batching p~2^{log2(p):.0f}")
    ledger_propagation()
