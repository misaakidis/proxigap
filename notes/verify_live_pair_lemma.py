"""N1 weight-matching lemma: ker(rho) closed form (s_census_pricing §17).

PREDICTIONS (before run, 2026-07-18):
  P1: For every omit om in mu_8, Orth has dim 3 and rank(rho)=2 on the
      7-point set Dh\\{om}; ker(rho) is 1-dimensional.
  P2: Closed form: v(-om)=0; v odd on the three full cells; with pair
      reps y0,y1,y2, the amplitudes alpha = y ∧ y^3
      (alpha_i = y_j y_k (y_k^2 - y_j^2)).
  P3: For every atom config, fiber-codim = 1  iff  <v_om|Sigma, W> = 0
      where W_s = eps_s * sqrt(s) * pi_E(s). Exactly 96 configs satisfy
      this, matching the §16 Boolean dictionary.

Claim: [DERIV] for P1–P2 (linear algebra on mu_8); [FACT-C] for P3
equivalence at tested primes.
"""
from __future__ import annotations

import sys
from itertools import combinations

sys.path.insert(0, "notes")
from verify_live_pair_delta import all_configs, matrix_rank  # noqa: E402
from verify_live_pair_N1 import antipode, cell_of  # noqa: E402
from verify_live_pair_signs import pred_A, pred_B, setup, w  # noqa: E402


def orth_basis(pts, p):
    V = [[pow(y, j, p) for j in range(4)] for y in pts]
    AT = [[V[r][c] % p for r in range(7)] for c in range(4)]
    A = [r[:] for r in AT]
    rank = 0
    pivots = [-1] * 7
    for col in range(7):
        piv = next((r for r in range(rank, 4) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(4):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(7)]
        pivots[col] = rank
        rank += 1
    out = []
    for j in range(7):
        if pivots[j] >= 0:
            continue
        v = [0] * 7
        v[j] = 1
        for col, pr in enumerate(pivots):
            if pr >= 0:
                v[col] = (-A[pr][j]) % p
        out.append(v)
    return out, rank


def rho_rank(orth, pts, cells, p):
    R = [
        [
            sum((v[i] for i, y in enumerate(pts) if cell_of(y, p) == c), 0) % p
            for c in cells
        ]
        for v in orth
    ]
    return matrix_rank([r[:] for r in R], p, ncols=4), R


def ker_rho_numeric(pts, cells, p):
    orth, _ = orth_basis(pts, p)
    rR, R = rho_rank(orth, pts, cells, p)
    assert rR == 2 and len(orth) == 3
    AT = [[R[r][c] % p for r in range(3)] for c in range(4)]
    A = [r[:] for r in AT]
    rank = 0
    pivots = [-1] * 3
    for col in range(3):
        piv = next((r for r in range(rank, 4) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(4):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(3)]
        pivots[col] = rank
        rank += 1
    free = [j for j in range(3) if pivots[j] < 0]
    assert len(free) == 1
    j = free[0]
    a = [0] * 3
    a[j] = 1
    for col, pr in enumerate(pivots):
        if pr >= 0:
            a[col] = (-A[pr][j]) % p
    v = [0] * 7
    for k in range(3):
        for i in range(7):
            v[i] = (v[i] + a[k] * orth[k][i]) % p
    return {pts[i]: v[i] for i in range(7)}


def ker_rho_closed(om, Dh, p):
    """v(-om)=0; odd on three full cells; alpha = y ∧ y^3."""
    mate = antipode(om, p)
    reps = []
    for y in Dh:
        if y in (om, mate):
            continue
        ym = antipode(y, p)
        if y < ym:
            reps.append(y)
    assert len(reps) == 3
    y0, y1, y2 = reps
    a0 = (y1 * pow(y2, 3, p) - y2 * pow(y1, 3, p)) % p
    a1 = (y2 * pow(y0, 3, p) - y0 * pow(y2, 3, p)) % p
    a2 = (y0 * pow(y1, 3, p) - y1 * pow(y0, 3, p)) % p
    v = {mate: 0}
    for yi, ai in zip(reps, (a0, a1, a2)):
        v[yi] = ai % p
        v[antipode(yi, p)] = (-ai) % p
    return v


def proportional(v1, v2, p):
    sc = None
    for y in v1:
        a, b = v1[y] % p, v2[y] % p
        if a == 0 and b == 0:
            continue
        if a == 0 or b == 0:
            return False
        s = (a * pow(b, p - 2, p)) % p
        if sc is None:
            sc = s
        elif sc != s:
            return False
    return sc is not None


def run_P1_P2(p):
    Dh, cells, *_ = setup(p)
    ok = 0
    for om in Dh:
        pts = sorted(y for y in Dh if y != om)
        orth, rkV = orth_basis(pts, p)
        rR, _ = rho_rank(orth, pts, cells, p)
        if len(orth) != 3 or rkV != 4 or rR != 2:
            print(f"  FAIL dims om={om}: |Orth|={len(orth)} rkV={rkV} rR={rR}")
            continue
        vn = ker_rho_numeric(pts, cells, p)
        vc = ker_rho_closed(om, Dh, p)
        if proportional(vn, vc, p):
            ok += 1
        else:
            print(f"  FAIL closed form om={om}")
    print(f"RESULT P1/P2 p={p}: closed_match={ok}/8 ok={ok == 8}")
    return ok == 8


def run_P3(p):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    n1 = mism = dict_mism = 0
    for E, Sigma, signs, rows in all_configs(Dh, p):
        om = [y for y in Dh if y not in E and y not in Sigma][0]
        vc = ker_rho_closed(om, Dh, p)
        Ww = [w(E, s, e, p) for s, e in zip(Sigma, signs)]
        kill = sum((vc[s] * Ww[i]) % p for i, s in enumerate(Sigma)) % p == 0
        pts = list(E) + list(Sigma)
        B7 = [[basis[j][idx[pt]] for j in range(4)] for pt in pts]
        aug = [rows[i][:] + B7[i][:] for i in range(7)]
        cd = matrix_rank(aug, p, ncols=9) - matrix_rank(rows, p, ncols=5)
        if (cd == 1) != kill:
            mism += 1
        pred = pred_A(E, Sigma, signs, Dh, dlog, logpt, p) or pred_B(
            E, Sigma, signs, Dh, p
        )
        if (cd == 1) != pred:
            dict_mism += 1
        if cd == 1:
            n1 += 1
    ok = n1 == 96 and mism == 0 and dict_mism == 0
    print(
        f"RESULT P3 p={p}: N1={n1} kill<->cd_mism={mism} "
        f"dict<->cd_mism={dict_mism} ok={ok}"
    )
    return ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 641]
    assert all(run_P1_P2(p) and run_P3(p) for p in primes)
    print("N1 weight-matching lemma VERIFIED [DERIV+FACT-C]")
