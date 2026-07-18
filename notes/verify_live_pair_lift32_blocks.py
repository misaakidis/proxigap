"""Lift N1_4 block-4 structure (s_census_pricing §27).

PREDICTIONS (before run, 2026-07-18):
  P1: 6528 configs → 1632 atomic antipodal blocks of 4
      ({E,−E} × complementary signs). Fiber normals may merge pairs
      of atoms into size-8 classes (p-dependent count).
  P2: Every size-4 normal class is one atomic block; every size-8 class
      is exactly two atomic blocks sharing a normal.
  P3: Atomic blocks fire all-or-nothing (0 or 4 hits); size-8 classes
      fire in {0,4,8} with 4 = exactly one atom.
  P4: Same atom count 1632 at p∈{673,769}; merge counts may differ.

Claim: [FACT-C].
"""
from __future__ import annotations

import sys
import time
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import sample_fiber  # noqa: E402
from verify_almost_all_f_lift32 import (  # noqa: E402
    N1_4,
    build_n14_dictionary,
    rhs_from_re,
)
from verify_live_pair import re_from_r  # noqa: E402
from verify_live_pair_lift32 import N, cell_of, matrix_rank  # noqa: E402
from verify_live_pair_lift32_rate import left_null, solve_x  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def fiber_normal(rows, E, Sigma, cells, p):
    pts = list(E) + list(Sigma)
    B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
    U, _ = left_null(rows, p)
    C = [
        [
            sum(U[k][i] * B[i][j] for i in range(len(pts))) % p
            for j in range(len(cells))
        ]
        for k in range(len(U))
    ]
    assert matrix_rank([r[:] for r in C], p, ncols=len(cells)) == 1
    a = next(r for r in C if any(x % p for x in r))
    j = next(i for i in range(len(cells)) if a[i] % p)
    inv = pow(a[j], p - 2, p)
    return tuple((x * inv) % p for x in a)


def is_comp_signs(ss):
    if len(ss) != 2:
        return False
    a, b = list(ss)
    return a == tuple(-x for x in b)


def antipodal_atoms_in_group(group, p):
    """Split a normal-class into atomic {E,-E}×{σ,-σ} blocks of 4."""
    byE = defaultdict(lambda: defaultdict(set))  # E -> Sigma -> signs
    for E, Sigma, signs, rows in group:
        byE[E][Sigma].add(signs)
    atoms = []
    seen = set()
    for E in list(byE.keys()):
        Em = tuple(sorted((-y) % p for y in E))
        if Em not in byE:
            continue
        key = frozenset((E, Em))
        if key in seen:
            continue
        # match Sigma on E with some Sigma' on Em
        for S, sgs in byE[E].items():
            if not is_comp_signs(sgs):
                continue
            for Sm, sgsm in byE[Em].items():
                if not is_comp_signs(sgsm):
                    continue
                # one atom per (E,S)-(Em,Sm) pairing that covers 4 configs
                atom_key = frozenset({(E, S), (Em, Sm)})
                if atom_key in seen:
                    continue
                ncfg = len(sgs) + len(sgsm)
                if ncfg == 4:
                    seen.add(key)
                    seen.add(atom_key)
                    atoms.append((E, Em, S, Sm))
                    break
            else:
                continue
            break
    return atoms


def classify(p: int) -> dict:
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    t0 = time.time()
    print(f"building dictionary+normals p={p}...", flush=True)
    cfgs = build_n14_dictionary(p)
    assert len(cfgs) == N1_4
    by_a = defaultdict(list)
    for E, Sigma, signs, rows in cfgs:
        a = fiber_normal(rows, E, Sigma, cells, p)
        by_a[a].append((tuple(sorted(E)), tuple(sorted(Sigma)), signs, rows))
    sizes = Counter(len(v) for v in by_a.values())
    n_atoms = 0
    bad = 0
    for a, group in by_a.items():
        atoms = antipodal_atoms_in_group(group, p)
        n_atoms += len(atoms)
        if len(group) == 4 and len(atoms) != 1:
            bad += 1
        if len(group) == 8 and len(atoms) != 2:
            bad += 1
        if len(group) not in (4, 8):
            bad += 1
    ok = (
        n_atoms == 1632
        and bad == 0
        and sizes.get(4, 0) + sizes.get(8, 0) == len(by_a)
        and 4 * sizes.get(4, 0) + 8 * sizes.get(8, 0) == N1_4
    )
    print(
        f"RESULT blocks-static p={p}: normals={len(by_a)} sizes={dict(sizes)} "
        f"atoms={n_atoms} bad={bad} P1/P2={ok} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return {"p": p, "by_a": by_a, "ok": ok, "sizes": dict(sizes), "atoms": n_atoms}


def check_fires(p: int, by_a: dict, n_f: int = 50, seed: int = 3) -> bool:
    D = build_domain(p, N)
    rng = np.random.default_rng(seed)
    illegal = 0
    half8 = full8 = full4 = 0
    Ts = []
    for _ in range(n_f):
        re = re_from_r(sample_fiber(D, p, rng)[0], D, p)
        T = 0
        for a, group in by_a.items():
            hits = []
            for E, S, sg, rows in group:
                x = solve_x(rows, rhs_from_re(E, S, re), p)
                if x is not None and x[-1] % p:
                    hits.append((E, S, sg))
                    T += 1
            nh = len(hits)
            if nh == 0:
                continue
            if len(group) == 4:
                if nh == 4:
                    full4 += 1
                else:
                    illegal += 1
            else:  # size 8
                if nh == 8:
                    full8 += 1
                elif nh == 4:
                    # must be exactly one antipodal atom
                    Es = {E for E, S, sg in hits}
                    if len(Es) != 2:
                        illegal += 1
                    else:
                        E0 = next(iter(Es))
                        Em = tuple(sorted((-y) % p for y in E0))
                        if Es == {E0, Em}:
                            half8 += 1
                        else:
                            illegal += 1
                else:
                    illegal += 1
        Ts.append(T)
    only4 = all(t % 4 == 0 for t in Ts)
    ok = illegal == 0 and only4
    print(
        f"RESULT blocks-fire p={p} n_f={n_f}: full4={full4} half8={half8} "
        f"full8={full8} illegal={illegal} E[T]={sum(Ts)/len(Ts):.3f} "
        f"T_in_4Z={only4} P3={ok}",
        flush=True,
    )
    return ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [673, 769]
    all_ok = True
    for p in primes:
        assert (p - 1) % 32 == 0
        data = classify(p)
        all_ok &= data["ok"]
        all_ok &= check_fires(p, data["by_a"], n_f=50)
    print(f"ALL_OK={all_ok}")
    print("DONE")
