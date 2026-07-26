#!/usr/bin/env python3
"""Where does the 6th moment of S(u,v) live?  Dyadic level-set decomposition.

Theorem M / Cor M' (exc_is_a_sixth_moment.md): Conj:SA <=> sum_{u,v} |S|^6 =
O(n^3 p^2), with S(u,v) = sum_{x in mu_n} e_p(ux + v x^2).

Main measured only max |S| off-origin (~0.8n) and concluded the POINTWISE route
is dead.  The surviving shape is "large values are rare".  This script measures
which dyadic range of |S| actually carries the moment, i.e. whether the moment
is dominated by
  * the bulk  |S| ~ sqrt(n)   (square-root cancellation, target order), or
  * a sparse tail |S| ~ c n   (in which case a large-values / restricted-type
    estimate is the right tool and its required strength is readable off here).

Usage:
  python3 experiments/S_level_sets.py            # a few (n,p)
  python3 experiments/S_level_sets.py 32 1217
"""
from __future__ import annotations

import math
import sys

import numpy as np

from excess_measure_fit import subgroup


def moment_profile(n: int, p: int) -> dict:
    mu = np.array([int(x) for x in subgroup(n, p)], dtype=np.int64)
    mu2 = (mu * mu) % p
    tw = np.exp(2j * np.pi * np.arange(p) / p)

    S = np.zeros((p, p), dtype=np.complex128)
    for x, x2 in zip(mu, mu2):
        a = tw[(np.arange(p) * x) % p]
        b = tw[(np.arange(p) * x2) % p]
        S += np.outer(a, b)

    absS = np.abs(S)
    m6 = (absS**6).sum()
    r3 = m6 / p**2
    d3 = 6 * n**3 - 9 * n**2 + 4 * n

    # dyadic level sets in units of sqrt(n)
    root = math.sqrt(n)
    bands = []
    total = m6
    edges = [0.0]
    lam = 0.25
    while lam <= 4.01:
        edges.append(lam * root)
        lam *= 2
    edges.append(float(n) + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        mask = (absS >= lo) & (absS < hi)
        cnt = int(mask.sum())
        contrib = float((absS[mask] ** 6).sum())
        bands.append(
            dict(
                lo=lo,
                hi=hi,
                count=cnt,
                frac_pts=cnt / p**2,
                contrib=contrib,
                frac_moment=contrib / total if total else 0.0,
            )
        )
    return dict(
        n=n,
        p=p,
        max_absS=float(absS.max()),
        max_off=float(np.sort(absS.ravel())[-2]),
        R3=r3,
        D3=d3,
        R3_over_n3=r3 / n**3,
        bands=bands,
    )


def report(n: int, p: int) -> None:
    r = moment_profile(n, p)
    print(f"n={n} p={p}: R3={r['R3']:.1f} D3={r['D3']} R3/n^3={r['R3_over_n3']:.3f}")
    print(f"  max|S|={r['max_absS']:.2f} (n={n}, sqrt(n)={math.sqrt(n):.2f})")
    print(f"  {'band |S|':>18} {'#(u,v)':>9} {'%points':>8} {'%moment':>8}")
    for b in r["bands"]:
        if b["count"] == 0:
            continue
        print(
            f"  [{b['lo']:6.2f},{b['hi']:6.2f}) {b['count']:9d} "
            f"{100*b['frac_pts']:7.3f}% {100*b['frac_moment']:7.3f}%"
        )
    # where is the median of the moment?
    cum = 0.0
    for b in r["bands"]:
        cum += b["frac_moment"]
        if cum >= 0.5:
            print(
                f"  -> half the moment is carried by |S| < {b['hi']:.2f} "
                f"= {b['hi']/math.sqrt(n):.2f} sqrt(n)"
            )
            break


def main() -> None:
    if len(sys.argv) > 2:
        report(int(sys.argv[1]), int(sys.argv[2]))
        return
    for n, p in [(16, 257), (16, 337), (16, 353), (32, 1217), (32, 1153)]:
        report(n, p)
        print()


if __name__ == "__main__":
    main()
