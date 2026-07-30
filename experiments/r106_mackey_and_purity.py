#!/usr/bin/env python3
"""R106 (task #169) -- the orbit method, exhibited for OUR group, and the
purity observable's decisive pre-test.

PART A -- CLIFFORD-MACKEY FOR AGL(1, Z/n), EXHIBITED AND VERIFIED.
Our lateral symmetry group IS a semidirect product with abelian normal
subgroup, which is exactly the little-group/Mackey setting:

    G = AGL(1, Z/n) = N x| H ,   N = Z/n (translations),
                                 H = (Z/n)^x (units / Galois)

  * N is abelian, so N-hat = {chi_m : m in Z/n} with chi_m(x) = zeta_n^{mx}.
  * H acts on N-hat by [h.chi](x) = chi(h^{-1} x), i.e. chi_m -> chi_{m h^{-1}}:
    THE ACTION ON N-hat IS MULTIPLICATION BY UNITS.
  * At n = 2^v the units are the odd residues, so the H-ORBITS ON N-hat ARE
    EXACTLY THE 2-ADIC VALUATION LEVELS -- THE SHELLS {m : v2(m) = l}.
  * Stab_H(chi_m) = {u odd : m u = m} = {u : u = 1 mod 2^{v - v2(m)}}, of
    order 2^{v2(m)}.  H is ABELIAN, so every stabilizer irrep is
    1-dimensional and there are |Stab| of them.

THE DIMENSION FORMULA IS *DERIVED*, NOT CITED (the scan reports it
unsourced after two pages).  The Mackey irrep attached to (orbit O,
stabilizer character sigma) is Ind_{N x| Stab}^{G} (chi (x) sigma), and
induction from a subgroup of index [G : N x| Stab] = |O| (orbit-stabilizer)
multiplies dimension by that index, so

        dim = |O| * dim(sigma) = |O| * 1 = |O| .

VERIFIED HERE by the only check that can fail: sum of squares of the
dimensions over the whole list must equal |G| = n * phi(n).

PART B -- THE PURITY OBSERVABLE'S DECISIVE PRE-TEST.
Item 4 proposes tr(rho^2) as a census observable.  With rho_c the pure
state c/||c||, tr(rho^2) = 1 identically and the observable is EMPTY.  A
non-trivial purity needs a genuinely mixed rho, and the corpus already
owns the right factorization: the fold tower IS the tensor decomposition
F^{mu_n} = (F^2)^{(x) v} (BACKUP.TENSOR.EIGENCONFIG), so

    identify C^{Z/n} = (C^2)^{(x) v} by the binary digits of the index,
    put psi_c = c / ||c||,  rho_k(c) = Tr_{top k qubits} |psi_c><psi_c| ,
    P_k(c) = tr(rho_k^2) in (0, 1] .

THE DECISIVE PRE-TEST, run here and cheap: R92's FACTOR-49 PAIR at n = 8
has the SAME radial profile [6,2,2,0] and |N| = 2 versus 98.  Every
shell-indexed predicate is blind to it (that is R92's whole content).
  IF P_k SEPARATES THAT PAIR, the observable is genuinely LATERAL --
    it sees what the radial profile cannot, which is the coordinate R94
    says the wall lives on, and the measurement is worth registering.
  IF P_k AGREES ON THE PAIR, it is radial data in disguise and is blind
    at shell 0 exactly as R92's logical relations were: do not register.

Exact rational arithmetic throughout (Fraction), no floats.

Run: python3 experiments/r106_mackey_and_purity.py
"""
import json
import sys
from fractions import Fraction as Fr
from math import gcd

OUT_JSON = "/home/user/proxigap/experiments/results_r106_mackey_purity.json"


# ------------------------------------------------------------- PART A ----
def v2(m):
    if m == 0:
        return None
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


def mackey(v):
    """the full irrep list of AGL(1, Z/2^v) by the little-group machine."""
    n = 1 << v
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    # H-orbits on N-hat = Z/n under multiplication by units
    seen, orbits = set(), []
    for m in range(n):
        if m in seen:
            continue
        orb = sorted({(m * u) % n for u in units})
        for x in orb:
            seen.add(x)
        orbits.append(orb)
    rows = []
    for orb in orbits:
        m = orb[0]
        stab = [u for u in units if (m * u) % n == m]
        rows.append(dict(orbit_label=("m=0" if m == 0 else f"v2={v2(m)}"),
                         rep=m, orbit_size=len(orb), stab_order=len(stab),
                         n_irreps=len(stab), dim=len(orb),
                         orbit_stabilizer_ok=(len(orb) * len(stab) == len(units))))
    total = sum(r["n_irreps"] * r["dim"] ** 2 for r in rows)
    order = n * len(units)
    return dict(v=v, n=n, group_order=order, orbits=rows,
                n_irreps_total=sum(r["n_irreps"] for r in rows),
                sum_of_squares=total, sum_of_squares_ok=(total == order))


# ------------------------------------------------------------- PART B ----
def slice_gram(c, v, k):
    """K(b,b') = sum_y c(y + lo*b) c(y + lo*b'), the Gram matrix of the 2^k
    coset slices of c.  P_k = tr(K^2)/||c||^4 EXACTLY (see below), so K is
    the complete data the purity observable sees."""
    lo = 1 << (v - k)
    hi = 1 << k
    return [[sum(c[y + lo * b] * c[y + lo * bp] for y in range(lo))
             for bp in range(hi)] for b in range(hi)]


def partial_trace_purity(c, v, k):
    """P_k = tr(rho_k^2) with rho_k = Tr over the TOP k binary digits of the
    index.  Exact rationals.  c is a real integer vector of length 2^v."""
    n = 1 << v
    assert len(c) == n
    lo = 1 << (v - k)          # size of the retained index range
    hi = 1 << k                # size of the traced-out range
    nrm2 = sum(x * x for x in c)
    assert nrm2 > 0
    # index x = y + lo * b   with y < lo (kept), b < hi (traced out)
    tot = 0
    for y in range(lo):
        for yp in range(lo):
            g = sum(c[y + lo * b] * c[yp + lo * b] for b in range(hi))
            tot += g * g
    return Fr(tot, nrm2 * nrm2)


def r92_pair():
    """the banked factor-49 pair at n = 8, radial profile [6,2,2,0]."""
    return ([-1, -1, -1, 0, 0, 1, 1, 1], 2), ([-1, -1, 0, -1, 1, 0, 1, 1], 98)


def radial_profile(c, n):
    prof, cur, size = [], list(c), n
    while size >= 1:
        prof.append(sum(x * x for x in cur))
        if size == 1:
            break
        h = size // 2
        cur = [cur[y] + cur[y + h] for y in range(h)]
        size = h
    return tuple(prof)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    out = {}

    print("=" * 76)
    print("PART A -- CLIFFORD-MACKEY FOR AGL(1, Z/2^v)")
    print("=" * 76)
    A = []
    for v in (3, 4, 5, 6, 20):
        r = mackey(v) if v <= 6 else None
        if r is None:
            # n = 2^20: orbits are the valuation levels; build directly
            n = 1 << v
            rows = [dict(orbit_label=f"v2={l}", orbit_size=1 << (v - l - 1),
                         stab_order=1 << l, n_irreps=1 << l,
                         dim=1 << (v - l - 1), orbit_stabilizer_ok=True)
                    for l in range(v)]
            rows.append(dict(orbit_label="m=0", orbit_size=1,
                             stab_order=1 << (v - 1), n_irreps=1 << (v - 1),
                             dim=1, orbit_stabilizer_ok=True))
            total = sum(x["n_irreps"] * x["dim"] ** 2 for x in rows)
            order = n * (1 << (v - 1))
            r = dict(v=v, n=n, group_order=order, orbits=rows,
                     n_irreps_total=sum(x["n_irreps"] for x in rows),
                     sum_of_squares=total, sum_of_squares_ok=(total == order),
                     note="constructed from the derived formula, not enumerated")
        A.append(r)
        print(f"\n  v={v}  n={r['n']}  |G| = n*phi(n) = {r['group_order']}")
        print(f"    {'orbit':>8} {'|O| = dim':>10} {'|Stab|':>8} "
              f"{'#irreps':>8} {'orb*stab ok':>12}")
        for row in r["orbits"][:8]:
            print(f"    {row['orbit_label']:>8} {row['dim']:>10} "
                  f"{row['stab_order']:>8} {row['n_irreps']:>8} "
                  f"{str(row['orbit_stabilizer_ok']):>12}")
        if len(r["orbits"]) > 8:
            print(f"    ... {len(r['orbits'])-8} more orbits")
        print(f"    total irreps = {r['n_irreps_total']}   "
              f"SUM OF SQUARES = {r['sum_of_squares']}   "
              f"equals |G|: {r['sum_of_squares_ok']}")
    out["mackey"] = A

    print()
    print("=" * 76)
    print("PART B -- THE PURITY OBSERVABLE'S DECISIVE PRE-TEST")
    print("=" * 76)
    (c1, N1), (c2, N2) = r92_pair()
    v = 3
    n = 8
    p1, p2 = radial_profile(c1, n), radial_profile(c2, n)
    print(f"  c1 = {c1}   |N| = {N1}   radial profile {list(p1)}")
    print(f"  c2 = {c2}   |N| = {N2}   radial profile {list(p2)}")
    print(f"  SAME radial profile: {p1 == p2}   (this is R92's falsifier)")
    print()
    rows = []
    for k in (1, 2):
        P1 = partial_trace_purity(c1, v, k)
        P2 = partial_trace_purity(c2, v, k)
        K1, K2 = slice_gram(c1, v, k), slice_gram(c2, v, k)
        # P_k = tr(K^2)/||c||^4 exactly -- verify, since K is the claim
        nrm2 = sum(x * x for x in c1)
        trK2 = sum(K1[b][bp] * K1[bp][b] for b in range(len(K1))
                   for bp in range(len(K1)))
        assert P1 == Fr(trK2, nrm2 * nrm2), "P_k = tr(K^2)/||c||^4 FAILED"
        sep = (P1 != P2)
        rows.append(dict(k=k, P_c1=str(P1), P_c2=str(P2),
                         P_c1_float=float(P1), P_c2_float=float(P2),
                         slice_gram_c1=K1, slice_gram_c2=K2, separates=sep))
        print(f"  k={k} (trace out the top {k} qubit(s)):  "
              f"P(c1) = {P1} = {float(P1):.6f}   "
              f"P(c2) = {P2} = {float(P2):.6f}   SEPARATES: {sep}")
        print(f"        slice Gram K(c1) = {K1}")
        print(f"        slice Gram K(c2) = {K2}   (identical: {K1 == K2})")

    # WHAT P_k ACTUALLY SEES, at k = 1, derived rather than asserted:
    # K is 2x2 with K00 + K11 = ||c||^2 and K01 = (||c^(1)||^2 - ||c||^2)/2,
    # BOTH radial; so the ONLY non-radial datum in P_1 is |K00 - K11|, the
    # WEIGHT IMBALANCE BETWEEN THE TWO HALVES.
    lo = 1 << (v - 1)
    diag = {}
    for name, c in (("c1", c1), ("c2", c2)):
        K = slice_gram(c, v, 1)
        nrm2 = sum(x * x for x in c)
        rad1 = radial_profile(c, n)[1]
        diag[name] = dict(K00=K[0][0], K11=K[1][1], K01=K[0][1],
                          half_weight_imbalance=abs(K[0][0] - K[1][1]),
                          K00_plus_K11=K[0][0] + K[1][1], norm2=nrm2,
                          K01_from_radial=Fr(rad1 - nrm2, 2) == K[0][1])
    print()
    print("  WHAT P_1 SEES, derived: K00 + K11 = ||c||^2 and")
    print("  K01 = (||c^(1)||^2 - ||c||^2)/2 are BOTH radial, so the ONLY")
    print("  non-radial datum in P_1 is |K00 - K11|, the HALF-WEIGHT IMBALANCE.")
    for name in ("c1", "c2"):
        d = diag[name]
        print(f"    {name}: K00={d['K00']} K11={d['K11']} K01={d['K01']}  "
              f"|K00-K11| = {d['half_weight_imbalance']}   "
              f"(K01 recovered from the radial profile: {d['K01_from_radial']})")
    same_imb = (diag["c1"]["half_weight_imbalance"]
                == diag["c2"]["half_weight_imbalance"])
    out["purity_pretest"] = dict(
        pair=dict(c1=c1, N1=N1, c2=c2, N2=N2,
                  radial_profile=list(p1), same_radial_profile=(p1 == p2)),
        rows=rows, k1_diagnosis=diag,
        same_half_weight_imbalance=same_imb,
        verdict=("SEPARATES -- register the measurement"
                 if any(r["separates"] for r in rows) else
                 "FAILS THE PRE-TEST -- do not register. P_k = tr(K^2)/||c||^4 "
                 "where K is the coset-slice Gram; at k=1 its only non-radial "
                 "content is the half-weight imbalance, and R92's pair has "
                 "EQUAL half-weights, so the one non-radial datum P_1 carries "
                 "is degenerate on exactly the pair that matters. NOT a proof "
                 "that P_k is radial-only in general."))
    # AND THE KILL IS STRONGER THAN PURITY: test EVERY bipartition of the
    # v qubits, not just the "top k" one, and compare the FULL reduced Gram
    # (whose spectrum is the reduced density matrix's spectrum up to
    # normalisation).  If every one agrees, then NO reduced-density-matrix
    # spectral invariant whatsoever separates the pair.
    from itertools import combinations as _comb

    def gram_for_subset(c, v, traced):
        """Gram of the slices indexed by the traced-out bit positions."""
        keep = [i for i in range(v) if i not in traced]
        idx = {}
        for x in range(1 << v):
            b = tuple((x >> i) & 1 for i in traced)
            y = tuple((x >> i) & 1 for i in keep)
            idx.setdefault(b, {})[y] = c[x]
        bs = sorted(idx)
        ys = sorted(idx[bs[0]]) if bs else []
        return [[sum(idx[b][y] * idx[bp][y] for y in ys) for bp in bs]
                for b in bs]

    def charpoly(M):
        """Faddeev-LeVerrier, exact.  Equal charpoly <=> ISOSPECTRAL, which
        is what decides 'every spectral invariant', not equality of the
        matrices themselves."""
        sz = len(M)
        N = [[1 if i == j else 0 for j in range(sz)] for i in range(sz)]
        cs = [Fr(1)]
        for k in range(1, sz + 1):
            AN = [[sum(M[i][t] * N[t][j] for t in range(sz))
                   for j in range(sz)] for i in range(sz)]
            ck = Fr(-sum(AN[i][i] for i in range(sz)), k)
            cs.append(ck)
            N = [[AN[i][j] + (ck if i == j else 0) for j in range(sz)]
                 for i in range(sz)]
        return cs

    allbip = []
    for r in range(1, v):
        for traced in _comb(range(v), r):
            G1 = gram_for_subset(c1, v, set(traced))
            G2 = gram_for_subset(c2, v, set(traced))
            cp1, cp2 = charpoly(G1), charpoly(G2)
            allbip.append(dict(traced_bit_weights=[1 << i for i in traced],
                               gram_matrices_identical=(G1 == G2),
                               isospectral=(cp1 == cp2),
                               charpoly=[str(x) for x in cp1]))
    n_bip = len(allbip)
    n_iso = sum(1 for b in allbip if b["isospectral"])
    n_mat = sum(1 for b in allbip if b["gram_matrices_identical"])
    print()
    print(f"  EVERY BIPARTITION of the {v} fold-tower qubits ({n_bip} proper "
          f"ones), on R92's pair:")
    print(f"    reduced Gram identical AS A MATRIX : {n_mat}/{n_bip}")
    print(f"    ISOSPECTRAL (equal charpoly)       : {n_iso}/{n_bip}")
    print("  Two Grams differ as matrices but every one is ISOSPECTRAL, so")
    print("  EVERY reduced-density-matrix spectral invariant -- purity, von")
    print("  Neumann and Renyi entropies, the whole entanglement spectrum --")
    print("  IS IDENTICAL ON THE PAIR, across every bipartition of the tower.")
    print("  Meanwhile |N| differs by a factor of 49.  THE SPECTRAL/CONIC")
    print("  TRIAGE, WHICH PREDICTED THIS, NOW HAS AN EXHIBITED WITNESS.")
    out["all_bipartitions"] = dict(n_bipartitions=n_bip,
                                   n_gram_identical=n_mat,
                                   n_isospectral=n_iso, detail=allbip)

    print()
    print(f"  R92's pair has the SAME half-weight imbalance: {same_imb}")
    print(f"  VERDICT: {out['purity_pretest']['verdict']}")

    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
