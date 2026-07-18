"""Exact N1 dictionary: Boolean predicate = fiber-codim-1 (s_census §16).

PREDICTIONS then RESULTS: see s_census_pricing.md §16.
Closed form [FACT-C] at p in {97,641}:

Stratum A (3-sing, 64):
  E = AP3 in Z/8Z (one per cell); omit mate of midpoint;
  w equal on fresh antipodal pair; w opposite on endpoint mates.

Stratum B (pair+sing, 32):
  E = full cell c + singleton in -c; omit mate of singleton;
  Sigma = other two cells; weight pairs (a1,b1),(a2,b2) satisfy
  (a1,b1)=-(a2,b2) or (a1,b1)=-(b2,a2).

w(y) = eps(y) * tonelli(y) * pi_E(y).
"""
from __future__ import annotations

import sys

import sympy as sp

sys.path.insert(0, "notes")
from verify_live_pair import N, vanish_poly, tonelli  # noqa: E402
from verify_live_pair_N1 import antipode, cell_of, e_type  # noqa: E402
from verify_live_pair_delta import all_configs, matrix_rank  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def eval_poly(c, y, p):
    v = 0
    for cf in reversed(c):
        v = (v * y + int(cf)) % p
    return v


def w(E, y, eps, p):
    return (eps * tonelli(y, p) * eval_poly(vanish_poly(E, p), y, p)) % p


def ap_params(logs):
    a, b, c = sorted(logs)
    for x, y, z in (
        (a, b, c),
        (a, c, b),
        (b, a, c),
        (b, c, a),
        (c, a, b),
        (c, b, a),
    ):
        d = (y - x) % 8
        if d and (z - y) % 8 == d:
            return x, d
    return None


def setup(p):
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    cells = sorted({y * y % p for y in Dh})
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if (y * y % p) == c else 0 for y in Dh] for c in cells]
    g = pow(int(sp.primitive_root(p)), (p - 1) // 8, p)
    dlog = {pow(g, i, p): i for i in range(8)}
    logpt = {i: pow(g, i, p) for i in range(8)}
    return Dh, cells, idx, basis, dlog, logpt


def cd_of(E, Sigma, signs, rows, basis, idx, p):
    pts = list(E) + list(Sigma)
    B7 = [[basis[j][idx[pt]] for j in range(4)] for pt in pts]
    aug = [rows[i][:] + B7[i][:] for i in range(7)]
    return matrix_rank(aug, p, ncols=9) - matrix_rank(rows, p, ncols=5)


def pred_A(E, Sigma, signs, Dh, dlog, logpt, p):
    if e_type(E, p)[0] != "3-sing":
        return False
    logs = tuple(dlog[y] for y in E)
    ad = ap_params(logs)
    if not ad:
        return False
    a, d = ad
    om = [y for y in Dh if y not in E and y not in Sigma][0]
    if dlog[om] != ((a + d) % 8 + 4) % 8:
        return False
    sm = {s: e for s, e in zip(Sigma, signs)}
    m0, m1 = logpt[(a + 4) % 8], logpt[((a + 2 * d) % 8 + 4) % 8]
    fresh = [y for y in Sigma if y not in (m0, m1)]
    if len(fresh) != 2:
        return False
    y1, y2 = sorted(fresh)
    if (w(E, y1, sm[y1], p) - w(E, y2, sm[y2], p)) % p != 0:
        return False
    if (w(E, m0, sm[m0], p) + w(E, m1, sm[m1], p)) % p != 0:
        return False
    return True


def pred_B(E, Sigma, signs, Dh, p):
    et, full, sing = e_type(E, p)
    if et != "pair+sing":
        return False
    cf, cs = next(iter(full)), next(iter(sing))
    if cs != (p - cf) % p:
        return False
    om = [y for y in Dh if y not in E and y not in Sigma][0]
    sing_pt = [y for y in E if cell_of(y, p) == cs][0]
    if om != antipode(sing_pt, p):
        return False
    sm = {s: e for s, e in zip(Sigma, signs)}
    pairs = []
    for y in sorted(Sigma):
        ym = antipode(y, p)
        if ym in sm and y < ym:
            pairs.append((w(E, y, sm[y], p), w(E, ym, sm[ym], p)))
    if len(pairs) != 2:
        return False
    (a1, b1), (a2, b2) = pairs
    return ((a1 + a2) % p == 0 and (b1 + b2) % p == 0) or (
        (a1 + b2) % p == 0 and (b1 + a2) % p == 0
    )


def verify(p):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    truth = set()
    pred = set()
    for E, Sigma, signs, rows in all_configs(Dh, p):
        key = (tuple(sorted(E)), tuple(sorted(Sigma)), signs)
        if cd_of(E, Sigma, signs, rows, basis, idx, p) == 1:
            truth.add(key)
        if pred_A(E, Sigma, signs, Dh, dlog, logpt, p) or pred_B(
            E, Sigma, signs, Dh, p
        ):
            pred.add(key)
    ok = truth == pred
    nA = sum(1 for k in pred if e_type(k[0], p)[0] == "3-sing")
    nB = sum(1 for k in pred if e_type(k[0], p)[0] == "pair+sing")
    print(
        f"RESULT p={p}: |N1|={len(truth)} |pred|={len(pred)} "
        f"equal={ok} A={nA} B={nB}"
    )
    return ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 641]
    assert all(verify(p) for p in primes)
    print("N1 dictionary CLOSED [FACT-C]")
