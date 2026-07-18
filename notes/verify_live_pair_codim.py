"""Fiber-codim lemma probes (s_census_pricing §17).

PREDICTIONS (before run, 2026-07-18):
  P1: Every N1 config has proportional left-null cell-sums ⇒ fiber-codim 1.
  P2: Continuous weight pairing alone is insufficient: on the pairing variety
      ~half the points have cd=1 and ~half cd=2. The discrete ray w=±W with
      W_y=√y π_E(y) hits exactly 4 cd=1 points (the dictionary signs).
  P3: On each dictionary geometry (8 pair+sing + 16 AP3), exactly 4 of 16
      signs have cd=1, and they coincide with pred_A / pred_B.

Claim: [FACT-C]. Algebraic identity minors(C(ε))=0 ⇔ weight rules still OPEN.
"""
from __future__ import annotations

import random
import sys
from collections import defaultdict
from itertools import permutations, product

sys.path.insert(0, "notes")
from verify_live_pair_delta import all_configs, coeff_matrix, matrix_rank, N  # noqa: E402
from verify_live_pair_N1 import antipode, cell_of, e_type  # noqa: E402
from verify_live_pair_signs import pred_A, pred_B, setup  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def is_geom_AP(E, p):
    return any((B * B) % p == (A * C) % p for A, B, C in permutations(E))


def left_null(rows, p):
    A = [r[:] for r in rows]
    n, m = 7, 5
    Aug = [A[i][:] + [1 if i == k else 0 for k in range(n)] for i in range(n)]
    rank = 0
    for col in range(m):
        piv = next((r for r in range(rank, n) if Aug[r][col] % p), None)
        if piv is None:
            continue
        Aug[rank], Aug[piv] = Aug[piv], Aug[rank]
        inv = pow(Aug[rank][col], p - 2, p)
        Aug[rank] = [(v * inv) % p for v in Aug[rank]]
        for r in range(n):
            if r != rank and Aug[r][col] % p:
                f = Aug[r][col]
                Aug[r] = [(Aug[r][j] - f * Aug[rank][j]) % p for j in range(m + n)]
        rank += 1
    return [Aug[r][m:] for r in range(rank, n)], rank


def cell_sums(Nrow, pts, cells, p):
    return [
        sum(Nrow[i] for i, pt in enumerate(pts) if cell_of(pt, p) == c) % p
        for c in cells
    ]


def proportional(a, b, p):
    for i in range(len(b)):
        if b[i] % p:
            lam = (a[i] * pow(b[i], p - 2, p)) % p
            return all((a[j] - lam * b[j]) % p == 0 for j in range(len(a)))
    return all(x % p == 0 for x in a)


def fiber_cd(rows, E, Sigma, cells, p):
    pts = list(E) + list(Sigma)
    B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
    aug = [rows[i][:] + B[i][:] for i in range(7)]
    return matrix_rank(aug, p, ncols=9) - matrix_rank(rows, p, ncols=5)


def fiber_cd_from_weights(E, Sigma, ws, cells, p):
    rows = []
    for e in E:
        rows.append([pow(e, j, p) for j in range(4)] + [0])
    for sig, ww in zip(Sigma, ws):
        rows.append([pow(sig, j, p) for j in range(4)] + [(-ww) % p])
    return matrix_rank(rows, p, ncols=5), fiber_cd(rows, E, Sigma, cells, p)


def run_P1(p):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    ok = n = 0
    for E, Sigma, signs, rows in all_configs(Dh, p):
        if not (
            pred_A(E, Sigma, signs, Dh, dlog, logpt, p)
            or pred_B(E, Sigma, signs, Dh, p)
        ):
            continue
        n += 1
        Nrows, rA = left_null(rows, p)
        pts = list(E) + list(Sigma)
        cs = [cell_sums(nr, pts, cells, p) for nr in Nrows]
        if (
            len(cs) == 2
            and proportional(cs[0], cs[1], p)
            and matrix_rank(cs, p, ncols=4) == 1
            and rA == 5
        ):
            ok += 1
    print(f"RESULT P1 p={p}: checked={n} prop_cd1={ok} ok={ok == n == 96}")
    return ok == n == 96


def run_P2(p):
    from verify_live_pair import tonelli, vanish_poly

    Dh, cells, idx, basis, dlog, logpt = setup(p)
    E = Sigma = None
    for E0, Sigma0, signs, rows in all_configs(Dh, p):
        if pred_B(E0, Sigma0, signs, Dh, p):
            E, Sigma = list(E0), list(Sigma0)
            break
    pi = vanish_poly(E, p)
    W = []
    for y in Sigma:
        v = 0
        for cf in reversed(pi):
            v = (v * y + cf) % p
        W.append((tonelli(y, p) * v) % p)
    # discrete ±W ray
    n_cd1 = 0
    for eps in product((-1, 1), repeat=4):
        ws = [(eps[i] * W[i]) % p for i in range(4)]
        rA, cd = fiber_cd_from_weights(E, Sigma, ws, cells, p)
        if cd == 1:
            n_cd1 += 1
    # continuous pairing variety sample (both rules)
    rng = random.Random(0)
    hist = {1: 0, 2: 0}
    pairs = []
    for y in sorted(Sigma):
        ym = antipode(y, p)
        if y < ym:
            pairs.append((y, ym))
    (u, um), (v, vm) = pairs
    for _ in range(100):
        a1, b1 = rng.randrange(1, p), rng.randrange(1, p)
        for rule in (1, 2):
            sm = {}
            if rule == 1:
                sm[u], sm[um], sm[v], sm[vm] = a1, b1, (-a1) % p, (-b1) % p
            else:
                sm[u], sm[um], sm[v], sm[vm] = a1, b1, (-b1) % p, (-a1) % p
            ws = [sm[y] for y in Sigma]
            rA, cd = fiber_cd_from_weights(E, Sigma, ws, cells, p)
            if rA == 5 and cd in (1, 2):
                hist[cd] += 1
    print(
        f"RESULT P2 p={p}: E={E} pmW_cd1={n_cd1} (expect 4) "
        f"cont_pair hist={hist} (expect both >0)"
    )
    return n_cd1 == 4 and hist[1] > 0 and hist[2] > 0


def run_P3(p):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    # dictionary geometries
    ps_geos = []
    for full_c in cells:
        sing_c = (-full_c) % p
        if sing_c not in cells or sing_c == full_c:
            continue
        for sing_pt in [y for y in Dh if cell_of(y, p) == sing_c]:
            full_pts = [y for y in Dh if cell_of(y, p) == full_c]
            E = sorted(full_pts + [sing_pt])
            Sigma = sorted(
                y
                for c in cells
                if c not in (full_c, sing_c)
                for y in Dh
                if cell_of(y, p) == c
            )
            ps_geos.append((E, Sigma))

    s3_geos = []
    by_cell = defaultdict(list)
    for y in Dh:
        by_cell[cell_of(y, p)].append(y)
    for omit_c in cells:
        used = [c for c in cells if c != omit_c]
        for pts in product(*[by_cell[c] for c in used]):
            E = sorted(pts)
            if not is_geom_AP(E, p):
                continue
            # unique working omit = mate of midpoint; Sigma determined by pred
            # enumerate all omits that leave |Sigma|=4
            for om in Dh:
                if om in E:
                    continue
                Sigma = sorted(y for y in Dh if y not in E and y != om)
                if len(Sigma) != 4:
                    continue
                s3_geos.append((E, Sigma))

    bad = 0
    # pair+sing: 8 geos × 16 signs
    for E, Sigma in ps_geos:
        n_cd1 = n_pred = 0
        for signs in product((-1, 1), repeat=4):
            rows = coeff_matrix(E, Sigma, signs, p)
            cd = fiber_cd(rows, E, Sigma, cells, p)
            pr = pred_B(E, Sigma, signs, Dh, p)
            n_cd1 += cd == 1
            n_pred += pr
            if (cd == 1) != pr:
                bad += 1
        if n_cd1 != 4 or n_pred != 4:
            bad += 1
            print(f"  FAIL B E={E}: cd1={n_cd1} pred={n_pred}")

    # 3-sing: each special E has exactly one omit with 4 good signs
    by_E = defaultdict(list)
    for E, Sigma in s3_geos:
        by_E[tuple(E)].append(Sigma)
    for E, Sigmas in by_E.items():
        E = list(E)
        total_cd1 = total_pred = 0
        for Sigma in Sigmas:
            for signs in product((-1, 1), repeat=4):
                rows = coeff_matrix(E, Sigma, signs, p)
                cd = fiber_cd(rows, E, Sigma, cells, p)
                pr = pred_A(E, Sigma, signs, Dh, dlog, logpt, p)
                total_cd1 += cd == 1
                total_pred += pr
                if (cd == 1) != pr:
                    bad += 1
        if total_cd1 != 4 or total_pred != 4:
            bad += 1
            print(f"  FAIL A E={E}: cd1={total_cd1} pred={total_pred}")

    print(
        f"RESULT P3 p={p}: pair+sing_geos={len(ps_geos)} special_E={len(by_E)} "
        f"mismatches={bad} ok={bad == 0}"
    )
    return bad == 0


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    all_ok = True
    for p in primes:
        all_ok &= run_P1(p)
        all_ok &= run_P2(p)
        all_ok &= run_P3(p)
    print(f"ALL_OK={all_ok}")
