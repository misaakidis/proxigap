"""N1 sign / special-E structure (s_census_pricing §16).

PREDICTIONS (before run, 2026-07-18):
  P1: Every pair+sing geometric support has good signs = coset of a rank-2
      subgroup of {±1}^4 ≅ (F_2)^4 (size 4).
  P2: Special 3-sing E = geometric APs in μ₈: ∃ ordering with B² ≡ A·C (mod p)
      (equivalently 3-term AP in any discrete-log chart Z/8). Among 32
      one-per-three-cells triples, exactly 16.
  P3: Each special 3-sing E has exactly one working omit (mate of one E-pt)
      and good signs an affine 2-flat (size 4).
  P4: 8·4 + 16·4 = 96 = N₁ at p ∈ {97,193,641}.

Claim: [FACT-C]. Which affine coset (closed form without rank(C)) remains OPEN.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import permutations, product

sys.path.insert(0, "notes")
from verify_live_pair_delta import all_configs, matrix_rank, N, coeff_matrix  # noqa: E402
from verify_live_pair_N1 import e_type, cell_of  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def is_geom_AP(E, p):
    """Chart-free 3-term AP in μ₈: some ordering satisfies B² = A·C."""
    return any((B * B) % p == (A * C) % p for A, B, C in permutations(E))


def rank_C(rows, E, Sigma, Dh, basis, p):
    idx = {y: i for i, y in enumerate(Dh)}
    pts = list(E) + list(Sigma)
    B7 = [[basis[j][idx[pt]] for j in range(4)] for pt in pts]
    A = [rows[i][:] + [1 if i == k else 0 for k in range(7)] for i in range(7)]
    rank = 0
    for col in range(5):
        piv = next((r for r in range(rank, 7) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(7):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(12)]
        rank += 1
    left = [A[r][5:] for r in range(rank, 7)]
    C = [
        [sum(left[k][i] * B7[i][j] for i in range(7)) % p for j in range(4)]
        for k in range(len(left))
    ]
    return matrix_rank(C, p, ncols=4)


def tobit(signs):
    return tuple(0 if s == 1 else 1 for s in signs)


def is_affine_2flat(bitvecs):
    if len(bitvecs) != 4:
        return False
    base = bitvecs[0]
    diffs = {tuple(a ^ b for a, b in zip(v, base)) for v in bitvecs}
    if len(diffs) != 4:
        return False
    # closed under xor => subgroup of order 4 => rank 2
    return all(
        tuple(a ^ b for a, b in zip(x, y)) in diffs for x in diffs for y in diffs
    )


def run(p=97):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({y * y % p for y in Dh})
    basis = [[1 if (y * y % p) == c else 0 for y in Dh] for c in cells]

    # --- pair+sing ---
    ps_E = 0
    ps_ok = True
    for full_c in cells:
        sing_c = (-full_c) % p
        if sing_c not in cells or sing_c == full_c:
            continue
        for sing_pt in [y for y in Dh if cell_of(y, p) == sing_c]:
            full_pts = [y for y in Dh if cell_of(y, p) == full_c]
            E = sorted(full_pts + [sing_pt])
            Sigma = sorted(
                y for c in cells if c not in (full_c, sing_c) for y in Dh if cell_of(y, p) == c
            )
            ps_E += 1
            good = []
            for signs in product((-1, 1), repeat=4):
                rows = coeff_matrix(E, Sigma, signs, p)
                if rank_C(rows, E, Sigma, Dh, basis, p) == 1:
                    good.append(tobit(signs))
            if len(good) != 4 or not is_affine_2flat(good):
                ps_ok = False
                print(f"  FAIL pair+sing E={E} n_good={len(good)} flat={is_affine_2flat(good)}")

    # --- 3-sing ---
    by_E = defaultdict(list)
    for E, Sigma, signs, rows in all_configs(Dh, p):
        et, _, _ = e_type(E, p)
        if et != "3-sing":
            continue
        if rank_C(rows, E, Sigma, Dh, basis, p) != 1:
            continue
        omitted = [y for y in Dh if y not in E and y not in Sigma][0]
        by_E[tuple(sorted(E))].append((omitted, tobit(signs)))

    s3_ok = True
    for E, items in by_E.items():
        omits = {om for om, _ in items}
        if len(omits) != 1:
            s3_ok = False
            print(f"  FAIL 3-sing E={E} omits={omits}")
            continue
        bits = [b for _, b in items]
        if len(bits) != 4 or not is_affine_2flat(bits):
            s3_ok = False
            print(f"  FAIL 3-sing E={E} n={len(bits)} flat={is_affine_2flat(bits)}")

    # P2: special E = geometric APs
    geom_ok = all(is_geom_AP(E, p) for E in by_E) and len(by_E) == 16
    # count all 3-sing vs AP
    by_cell = defaultdict(list)
    for y in Dh:
        by_cell[cell_of(y, p)].append(y)
    n_ap = 0
    for omit_c in cells:
        used = [c for c in cells if c != omit_c]
        for pts in product(*[by_cell[c] for c in used]):
            if is_geom_AP(pts, p):
                n_ap += 1

    n1 = ps_E * 4 + len(by_E) * 4
    print(
        f"RESULT N1-signs p={p}: pair+sing_E={ps_E} (expect 8) "
        f"special_3sing_E={len(by_E)} (expect 16) AP3_count={n_ap} "
        f"N1_count={n1} (expect 96) "
        f"ps_flats_ok={ps_ok} s3_flats_ok={s3_ok} geom_AP_ok={geom_ok}"
    )
    return ps_E, len(by_E), n1, ps_ok and s3_ok and geom_ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    all_ok = True
    for p in primes:
        _, _, n1, ok = run(p)
        all_ok &= ok and n1 == 96
    print(f"ALL_OK={all_ok}")
