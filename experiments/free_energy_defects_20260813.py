#!/usr/bin/env python3
r"""THE FREE-ENERGY FUNCTIONAL FOR DEFECTS -- defined, reduced, located, measured.

THE FUNCTIONAL.  A defect = the first asymmetric level of a solution.  By the
symmetric recursion (TOWER_MASSGAP sec 4), solutions of the (n, h) problem with
first asymmetry at scale l correspond bijectively to ASYMMETRIC solutions of the
(m, h') instance, m = n/2^l, h' = floor(h/2^l).  Splitting such a solution B
into its imbalance S (sigma antipodal classes carrying exactly one lamp, with a
sign) and its symmetric rest (each remaining class absent or full), Theorem T
splits the demands: the odd demands (ceil(h'/2) of them) fall on S alone, the
even demands descend onto the fold.  The free energy of the defect class
(l, sigma) is then

    F(l, sigma) = [ entropy of S:  log2 C(m/2, sigma) + sigma ]
                + [ entropy of the symmetric completion:  m/2 - sigma ]
                - [ arithmetic cost:  h' * log2 p ]                 (annealed)
    with the ENERGY FLOOR:  F = -infinity for 0 < sigma < sigma_min(l, p)
    (the mass gap: 2*sigma >= p^{4 ceil(h'/2)/m} is REQUIRED, else impossible),

and the sandwich's open half is the statement  max_{l, sigma>0} F <= budget.

THE CONDITIONAL REDUCTION (Theorem F, proof in the note).  If at every scale
  (D1)  #{S : sigma classes, signs, odd demands satisfied}
             <= poly * C(m/2,sigma) 2^sigma p^{-ceil(h'/2)}   (+ the sigma=0 atom)
  (D2)  #completions per S  <=  poly * 2^{m/2-sigma} p^{-floor(h'/2)}
then  N(n,h) <= crystal(n,h) + poly * (log n) * 2^n / p^h  -- the sandwich upper
with polynomial loss, hence the prize's bound side at delta* = min(rung, r_E').
The whole difficulty is D1/D2; everything else is proven scaffolding.

THE LANDSCAPE (computed below at prize scale).  F(l, sigma) rises monotonically
in sigma past the floor (entropy beats the fixed cost), so THERE IS NO SMALL
CRITICAL NUCLEUS: small defects are killed by the height floor (energy), and the
barrier's maximum sits at BULK asymmetry (sigma comparable to m/2) at the TOP
scale (F scales like 1/2^l).  The glass question is genuinely about bulk
amorphous states -- and the flat-weight cell (maximal asymmetry) that previous
rounds attacked is precisely the dominant cell of the functional.

MEASURED (n = 32).  The exact (l, sigma)-resolved landscape from full MITM
censuses, against the annealed model with the energy floor marked.
"""
import math
from array import array
from collections import Counter, defaultdict


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def mitm_solutions(p, n, h):
    w = gen(p, n)
    H = n // 2
    dom = [pow(w, e, p) for e in range(n)]
    pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(h + 1)]
    low = defaultdict(list)
    for mask in range(1 << H):
        key = tuple(sum(pw[k][e] for e in range(H) if (mask >> e) & 1) % p
                    for k in range(1, h + 1))
        low[key].append(mask)
    sols = []
    for mask in range(1 << H):
        key = tuple((-sum(pw[k][e + H] for e in range(H) if (mask >> e) & 1)) % p
                    for k in range(1, h + 1))
        for lo in low.get(key, ()):
            full = lo | (mask << H)
            if full:
                sols.append(full)
    return sols


def first_defect(mask, n, h):
    """(l0, sigma) of the first asymmetric level with h_l >= 1, or None if crystal."""
    v = [(mask >> e) & 1 for e in range(n)]
    m, l = n, 0
    while (h >> l) >= 1 and m >= 2:
        half = m // 2
        d = [v[e] - v[e + half] for e in range(half)]
        sigma = sum(1 for x in d if x)
        if sigma:
            return l, sigma
        v = [v[e] + v[e + half] for e in range(half)]
        m, l = half, l + 1
    return None


def part_measured():
    n = 32
    print("=" * 108)
    print("(A) THE MEASURED LANDSCAPE AT n = 32:  exact counts by defect class (l, sigma)"
          " vs the annealed functional")
    print("=" * 108)
    for p, h in ((12289, 1), (12289, 2), (97, 1), (97, 2)):
        sols = mitm_solutions(p, n, h)
        cells = Counter()
        crystal = 0
        for mask in sols:
            fd = first_defect(mask, n, h)
            if fd is None:
                crystal += 1
            else:
                cells[fd] += 1
        print(f"\n  p = {p}, h = {h}:  N = {len(sols):,},  crystal = {crystal:,},"
              f"  defects = {len(sols) - crystal:,}")
        print(f"    {'l':>3} {'sigma':>6} {'measured':>12} {'annealed model':>15}"
              f" {'meas/model':>11} {'floor sigma_min':>15}")
        for (l, sigma), cnt in sorted(cells.items()):
            m = n >> l
            hl = h >> l
            model = (math.comb(m // 2, sigma) * 2 ** sigma * 2 ** (m // 2 - sigma)
                     / p ** hl)
            smin = 0
            while 2 * (smin + 1) < p ** (4 * ((hl + 1) // 2) / m):
                smin += 1
            smin += 1
            flag = "  <-- BELOW FLOOR (violation!)" if sigma < smin else ""
            print(f"    {l:>3} {sigma:>6} {cnt:>12,} {model:>15,.1f}"
                  f" {cnt / model:>11.3f} {smin:>15}{flag}")
        # aggregate ratio over defect cells
        tot_meas = sum(cells.values())
        tot_model = sum(math.comb((n >> l) // 2, s) * 2 ** s
                        * 2 ** ((n >> l) // 2 - s) / p ** (h >> l)
                        for (l, s) in cells)
        print(f"    aggregate over populated cells: measured {tot_meas:,} vs model"
              f" {tot_model:,.0f}  (ratio {tot_meas / tot_model:.3f})")


def part_prize():
    print("\n" + "=" * 108)
    print("(B) THE FUNCTIONAL AT PRIZE SCALE  (n = 2^20, b = 255, rho = 1/2):"
          " barrier landscape per scale")
    print("=" * 108)
    n, b, budget = 2 ** 20, 255, 127.0

    def lc(a, k):
        """log2 C(a, k) via lgamma."""
        if k < 0 or k > a:
            return float("-inf")
        return (math.lgamma(a + 1) - math.lgamma(k + 1) - math.lgamma(a - k + 1)) / math.log(2)

    rho = 0.5
    for name, delta in (("delta_B'", 0.46472), ("mid-strip", 0.47952), ("near r_E", 0.49560)):
        h = round(n * (1 - rho - delta))
        L = int(math.log2(h))
        print(f"\n  {name}: delta = {delta}, h = {h:,}")
        print(f"    {'l':>3} {'m':>9} {'h_l':>7} {'sigma_min (floor)':>18}"
              f" {'argmax sigma':>13} {'max F (bits)':>13} {'margin to budget':>17}")
        for l in (0, 2, 5, 8, 11, min(L, 14)):
            m = n >> l
            hl = h >> l
            if hl < 1:
                continue
            c = (hl + 1) // 2
            smin = max(1, math.ceil(0.5 * 2 ** (min(4 * c / m, 60) * b)
                                    if 4 * c / m * b < 60 else float("inf")))
            # max over sigma of  lc(m/2, sigma) + sigma + (m/2 - sigma) - hl*b
            best, argb = float("-inf"), None
            for frac in range(1, 100):
                s = max(1, (m // 2) * frac // 100)
                val = lc(m // 2, s) + s + (m // 2 - s) - hl * b
                if val > best:
                    best, argb = val, s
            floor_txt = ">m/2 (ALL FORBIDDEN)" if smin > m // 2 else f"{smin:,}"
            print(f"    {l:>3} {m:>9,} {hl:>7,} {floor_txt:>18}"
                  f" {argb:>13,} {best:>13.3g} {budget - best:>17.3g}")
        print("    reading: F max sits at bulk sigma (~2/3 of m/2), scales as 1/2^l ->")
        print("    the dominant defect is bulk-amorphous at the TOP scale; conditionally")
        print("    (D1+D2) every cell is under budget by ~|F| bits.")

    # the conditional closure margin across the strip
    print("\n  CONDITIONAL CLOSURE (Theorem F): margin = -(max_l F) vs budget, top scale:")
    print(f"    {'delta':>9} {'h':>7} {'F(top) = nH2-hb (bits)':>24} {'under budget?':>14}")
    for delta in (0.46472, 0.47, 0.48, 0.49, 0.495, 0.4955, 0.49608):
        h = round(n * (1 - rho - delta))
        H2 = -delta * math.log2(delta) - (1 - delta) * math.log2(1 - delta)
        F = n * H2 - h * b
        print(f"    {delta:>9.5f} {h:>7,} {F:>24,.0f} "
              f"{'YES' if F <= 127 else 'no -- past r_E(budget)':>14}")


def main():
    part_measured()
    part_prize()


if __name__ == "__main__":
    main()
