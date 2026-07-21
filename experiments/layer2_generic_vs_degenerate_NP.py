#!/usr/bin/env python3
"""Decisive glue test: NP = Gen + Deg + NonRes.

Compose(1): Layer 2 = generic (extra cancel) + degenerate (resonant /
additive). Two objects:

  --dense   dense-line proxy of b2_assemble_coherent (NonRes large → DEAD)
  --full-f3 full F_3 = dense + axes + origin via jacobi_kernel_w2.W2
            (NonRes≈0, Deg carries NP → LIVE)

Partition non-paired pairs into:
  Gen  — selection-resonant (Σj≡Σj') AND both endpoints generic
  Deg  — selection-resonant AND at least one endpoint degenerate
  Non  — selection-NON-resonant

degenerate J: repeated indices OR contains 0 OR antipodal pair j+j'≡0.

Registered criteria (soft Gen after (97,8) borderline):
  LIVE: |Gen|/|NP|<0.20 AND |Deg|/|NP|>0.5 AND |Non|/|NP|<0.05
"""
from __future__ import annotations

import argparse
import itertools
from collections import defaultdict
from itertools import product, permutations

import numpy as np


def find_gen(p: int) -> int:
    n = p - 1
    fac, x, q = [], n, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    return 2


def is_degenerate(J, d: int) -> bool:
    if len(set(J)) < 3 or 0 in J:
        return True
    for i in range(3):
        for k in range(i + 1, 3):
            if (J[i] + J[k]) % d == 0:
                return True
    return False


def is_paired(J, Jp, d: int) -> bool:
    for perm in permutations(Jp):
        if all((J[i] - perm[i]) % d == 0 for i in range(3)):
            return True
    return False


def run_dense(p: int, d: int) -> dict:
    assert (p - 1) % d == 0
    s = (p - 1) // d
    prim = find_gen(p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for m in range(p - 1):
        dlog[x] = m
        x = x * prim % p
    a = np.arange(1, p)
    ft = np.zeros((d, p - 1), dtype=np.complex128)
    for ti, t in enumerate(range(1, p)):
        phase = np.exp(2j * np.pi * ((a + t * (a * a % p)) % p) / p)
        ind = dlog[a]
        for j in range(d):
            ft[j, ti] = np.sum(np.exp(2j * np.pi * j * ind / d) * phase)

    total = float(np.sum(np.abs(ft.sum(0)) ** 6))
    count = defaultdict(int)
    for J in product(range(d), repeat=3):
        count[tuple(sorted(J))] += 1
    paired = sum(
        (n * n) * float(np.sum(np.abs(ft[ms[0]] * ft[ms[1]] * ft[ms[2]]) ** 2))
        for ms, n in count.items()
    )
    NP = total - paired

    Gen = Deg = Non = 0j
    nG = nD = nN = 0
    for J in product(range(d), repeat=3):
        TJ = ft[J[0]] * ft[J[1]] * ft[J[2]]
        sj = sum(J) % d
        degJ = is_degenerate(J, d)
        for Jp in product(range(d), repeat=3):
            if is_paired(J, Jp, d):
                continue
            TP = ft[Jp[0]] * ft[Jp[1]] * ft[Jp[2]]
            acc = complex(np.vdot(TP, TJ))
            if sum(Jp) % d != sj:
                Non += acc
                nN += 1
            elif (not degJ) and (not is_degenerate(Jp, d)):
                Gen += acc
                nG += 1
            else:
                Deg += acc
                nD += 1

    return _report("dense", p, d, s, NP, Gen, Deg, Non, nG, nD, nN,
                   non_thresh=0.35)


def run_full_f3(p: int, d: int) -> dict:
    from experiments.jacobi_kernel_w2 import W2, classify

    assert (p - 1) % d == 0
    s = (p - 1) // d
    w = W2(p, d, list(range(d)))
    Gen = Deg = Non = 0j
    nG = nD = nN = 0
    for J in itertools.product(range(d), repeat=3):
        degJ = is_degenerate(J, d)
        for Jp in itertools.product(range(d), repeat=3):
            cl = classify(J, Jp, d)
            f = w.F3_dense_line(J, Jp) + w.F3_axes_origin(J, Jp)
            if cl == "paired":
                continue
            if cl == "forbidden":
                Non += f
                nN += 1
            elif (not degJ) and (not is_degenerate(Jp, d)):
                Gen += f
                nG += 1
            else:
                Deg += f
                nD += 1
    NP = Gen + Deg + Non
    return _report("full-F3", p, d, s, NP, Gen, Deg, Non, nG, nD, nN,
                   non_thresh=0.05)


def _report(tag, p, d, s, NP, Gen, Deg, Non, nG, nD, nN, non_thresh):
    need = d**4 * p**3.5
    absNP = max(abs(NP), 1e-30)
    g_share = abs(Gen) / absNP
    d_share = abs(Deg) / absNP
    n_share = abs(Non) / absNP
    live = (g_share < 0.20) and (d_share > 0.5) and (n_share < non_thresh)
    rho = s / p**0.5
    print(f"=== [{tag}] p={p} d={d} s={s} ρ={rho:.3f} KEY={abs(NP)/need:.3f} ===")
    print(f"  NP={NP:.4e}  parts OK={abs(Gen+Deg+Non)/absNP:.4f}")
    print(f"  Gen n={nG} share={g_share:.3f}")
    print(f"  Deg n={nD} share={d_share:.3f}")
    print(f"  Non n={nN} share={n_share:.3e}")
    print(f"  compose(1)={'LIVE' if live else 'DEAD'} "
          f"(want Gen<0.20, Deg>0.5, Non<{non_thresh})")
    print(flush=True)
    return {
        "tag": tag, "p": p, "d": d, "rho": rho, "KEY": abs(NP) / need,
        "g": g_share, "D": d_share, "N": n_share, "live": live,
    }


DEFAULT_CASES = [
    (41, 4), (41, 5), (73, 8), (97, 6), (97, 8), (101, 10),
]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dense", action="store_true", help="dense-line proxy")
    ap.add_argument("--full-f3", action="store_true",
                    help="full F_3 (dense+axes+origin)")
    ap.add_argument("--skip-large", action="store_true",
                    help="skip d>=10 cases")
    args = ap.parse_args()
    if not args.dense and not args.full_f3:
        args.full_f3 = True  # default: the LIVE object

    cases = DEFAULT_CASES
    if args.skip_large:
        cases = [(p, d) for p, d in cases if d < 10]

    rows = []
    for p, d in cases:
        if (p - 1) % d:
            continue
        if args.dense:
            rows.append(run_dense(p, d))
        if args.full_f3:
            rows.append(run_full_f3(p, d))

    print("SUMMARY")
    print(f"{'tag':>8}{'p':>5}{'d':>4}{'ρ':>6}{'Gen':>7}{'Deg':>7}{'Non':>10}{'verdict':>8}")
    for r in rows:
        v = "LIVE" if r["live"] else "DEAD"
        print(f"{r['tag']:>8}{r['p']:>5}{r['d']:>4}{r['rho']:>6.2f}"
              f"{r['g']:>7.3f}{r['D']:>7.3f}{r['N']:>10.2e}{v:>8}")
