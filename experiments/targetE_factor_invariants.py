"""Discovery engine: factor the actual cyclotomic invariants at the spike.

Handoff idea 4.  At p = 7937, s = 64 the excess is 22x the birthday rate and sits
on ~34 free collision orbits.  PREDICTION: the whole spike is a handful (<= 3) of
PRIMITIVE resonances plus their unit / Galois translates, all sharing one prime
ideal above p.  Confirmation makes the "per-prime privacy" lemma concrete;
refutation is the first genuine evidence AGAINST ideal privacy.  Cheap either way.

For each free orbit, the invariant is

    x = sum_i zeta^{la_i} - sum_i zeta^{lb_i}   in  Z[zeta_s],   zeta = zeta_s,

a weight-6 sum of roots of unity (house <= 6).  Represent it as a polynomial in
Z[t]/(t^{s/2} + 1) (the s-th cyclotomic polynomial for s = 2^v) and compute the
exact norm  N(x) = Res(t^{s/2} + 1, x(t)).

TEST.  Unit/Galois translates have the SAME norm up to sign.  So:
  * few distinct |N(x)| across the orbits  => few primitives  => prediction holds;
  * many distinct |N(x)|                    => many independent resonances
                                               happen to share p => privacy fails.

Also reports the level-(v-1) invariant y = sum a_i^2 - sum b_i^2 in Z[zeta_{s/2}]
and its norm, and checks p | N(x), p | N(y).

NOTE the family here is WEIGHT 6.  notes/lit_verify_resonance_privacy.md studies
WEIGHT 4 (house <= 4) with census R(s) = 18, 69, 166 at s = 16, 32, 64.  Related
object type, not the identical family -- see notes/SESSION_2026-07-19_FINDINGS.md.
"""

from collections import Counter

import sympy as sp

from experiments.targetE_orbits import orbits


def norm_of_logs(pos_logs, neg_logs, s):
    """Exact N(x) for x = sum zeta^pos - sum zeta^neg in Z[zeta_s], s = 2^v.

    Uses Phi_s(t) = t^{s/2} + 1, so zeta^{s/2} = -1 folds exponents down.
    """
    half = s // 2
    coeff = [0] * half
    for L in pos_logs:
        L %= s
        if L >= half:
            coeff[L - half] -= 1
        else:
            coeff[L] += 1
    for L in neg_logs:
        L %= s
        if L >= half:
            coeff[L - half] += 1
        else:
            coeff[L] -= 1
    t = sp.symbols('t')
    poly = sum(c * t ** i for i, c in enumerate(coeff))
    if poly == 0:
        return 0
    return int(sp.resultant(t ** half + 1, sp.Poly(poly, t).as_expr(), t))


def run(p, s, label):
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    print(f"=== {label}: p={p} s={s}, {len(free)} free orbits ===")
    if not free:
        return

    rows = []
    for la, lb in free:
        Nx = norm_of_logs(list(la), list(lb), s)
        # level v-1 invariant.  With omega := zeta^2 of order s/2, a = zeta^L gives
        # a^2 = omega^L -- the exponent is L, NOT 2L.  (Earlier version passed 2L
        # and was wrong; the p | N(y) column was meaningless.)
        Ny = norm_of_logs([L % (s // 2) for L in la], [L % (s // 2) for L in lb], s // 2)
        rows.append((Nx, Ny, la, lb))

    okx = sum(1 for Nx, _, _, _ in rows if Nx != 0 and Nx % p == 0)
    oky = sum(1 for _, Ny, _, _ in rows if Ny != 0 and Ny % p == 0)
    print(f"    sanity: p | N(x) for {okx}/{len(rows)},  p | N(y) for {oky}/{len(rows)}")

    absx = Counter(abs(Nx) for Nx, _, _, _ in rows)
    print(f"    distinct |N(x)| values: {len(absx)}  (prediction: <= ~3 primitives)")
    for v, n in absx.most_common(8):
        fac = sp.factorint(v) if 0 < v < 10 ** 40 else {}
        # report the cofactor after removing p
        co = v
        k = 0
        while co % p == 0:
            co //= p
            k += 1
        print(f"      |N(x)|={v}  count={n}  p-adic val={k}  cofactor={co}"
              f"{'  factors=' + str(fac) if len(str(fac)) < 90 else ''}")

    absy = Counter(abs(Ny) for _, Ny, _, _ in rows)
    print(f"    distinct |N(y)| values: {len(absy)}")


if __name__ == "__main__":
    run(7937, 64, "SPIKE r2=22.25")
    run(2113, 64, "CONTROL r2=0.95")
