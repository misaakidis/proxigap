"""Antipodal N1 blocks share a fiber normal (s_census_pricing §21).

PREDICTIONS (before run, 2026-07-18):
  P1: The 96 N1 configs partition into 24 blocks of 4, each block sharing
      one normalized fiber normal a ∈ F_p^4.
  P2: Each block is {E,−E} × a complementary sign pair {σ,−σ}
      (2 geometries × 2 signs).
  P3: Identical at p∈{97,193,641}.
  P4: T-fire (§20) = one full block ⇒ T∈{0,4} with 24 block indicators
      of rate (p−1)/p².

Claim: [FACT-C]. Sign transport E→−E is not global keep/flip (OPEN as
closed form); block structure itself is solid.
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict

sys.path.insert(0, "notes")
from verify_live_pair_delta import all_configs, N  # noqa: E402
from verify_live_pair_N1 import cell_of  # noqa: E402
from verify_live_pair_signs import cd_of, setup  # noqa: E402
from verify_live_pair_weil import left_null, matrix_rank  # noqa: E402


def fiber_normal(rows, E, Sigma, cells, p):
    pts = list(E) + list(Sigma)
    B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
    U, _ = left_null(rows, p)
    C = [
        [sum(U[k][i] * B[i][j] for i in range(7)) % p for j in range(4)]
        for k in range(len(U))
    ]
    assert matrix_rank(C, p, 4) == 1
    a = next(r for r in C if any(x % p for x in r))
    j = next(i for i in range(4) if a[i] % p)
    inv = pow(a[j], p - 2, p)
    return tuple((x * inv) % p for x in a)


def is_comp_pair(ss):
    if len(ss) != 2:
        return False
    a, b = list(ss)
    return a == tuple(-x for x in b)


def run(p):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    cfgs = []
    for E, Sigma, signs, rows in all_configs(Dh, p):
        if cd_of(E, Sigma, signs, rows, basis, idx, p) != 1:
            continue
        a = fiber_normal(rows, E, Sigma, cells, p)
        cfgs.append((tuple(sorted(E)), tuple(sorted(Sigma)), signs, a))
    by_a = defaultdict(list)
    for c in cfgs:
        by_a[c[3]].append(c)
    sizes = Counter(len(v) for v in by_a.values())
    ok = 0
    for a, group in by_a.items():
        if len(group) != 4:
            continue
        Es = {E for E, _, _, _ in group}
        E0 = next(iter(Es))
        Em = tuple(sorted((-y) % p for y in E0))
        if Es != {E0, Em}:
            continue
        byE = defaultdict(list)
        for E, Sigma, signs, _ in group:
            byE[E].append(signs)
        if is_comp_pair(set(byE[E0])) and is_comp_pair(set(byE[Em])):
            ok += 1
    print(
        f"RESULT blocks p={p}: N1={len(cfgs)} normals={len(by_a)} "
        f"sizes={dict(sizes)} antipodal_comp_blocks={ok} "
        f"ok={ok == 24 and len(by_a) == 24 and sizes == {4: 24}}"
    )
    return ok == 24 and len(by_a) == 24


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    print(f"ALL_OK={all(run(p) for p in primes)}")
