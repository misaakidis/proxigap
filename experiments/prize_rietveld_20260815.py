#!/usr/bin/env python3
"""THE RIETVELD BENCH -- fitting, not probing.

Rounds 31-40 built MEASUREMENT MACHINES (goniometer, spectrometer, diffractometer,
interferometer, mass spectrometer, Patterson, tomograph, thermodynamic bench, bispectrum).
Crystallography's other half is FITTING: you refine a structural model against the whole
pattern, report an agreement factor, and then look at the DIFFERENCE MAP -- the residual after
subtracting the model, which is where the atoms the model missed show up.

This programme has had no fitting tool.  Its only agreement statistic is the scalar
maxB / model, which says how big the miss is and nothing about WHERE it is.

WHAT THIS DOES.  For the argmax pair of a cell, take every bad direction, classify its witness
agreement set A by its coset-occupancy SHAPE at every 2-power level, and tabulate observed
counts against the five-term model's per-term predictions:

  pullback(m)          A is a union of full mu_m-cosets                 <-> quotient term
  partial(m,e)         a full cosets + e cosets holding one point each  <-> partial-pullback term
  fibre(m)             A inside one coset plus one exchange point       <-> fibre term
  generic              none of the above                                <-> entropy term

The RESIDUAL is the generic count against the entropy term, and the R-factor is the usual
R_wp = sum|obs - calc| / sum obs taken over the classes.  A structured class appearing where
the model predicts none is a difference-map peak: a mechanism the model does not name.

Run:  python3 experiments/prize_rietveld_20260815.py
"""
import functools
import itertools
import os
import sys
from collections import Counter
from math import comb

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_cell_20260815 import FastCell  # noqa: E402
from prize_overnight_structure_20260815 import (  # noqa: E402
    five_term_model, search_maxB)

print = functools.partial(print, flush=True)


def shape(A, n):
    """Classify an agreement set by coset occupancy, deepest nontrivial level first.

    TWO CORRECTIONS, both caught by the R_free control (random pairs must classify as
    "generic" in the majority; a classifier that labels everything is measuring nothing).
      (1) At m = 2 a coset has two slots, so "a full cosets plus e singletons" is automatic.
          The `partial` class is therefore restricted to m >= 4.
      (2) At m = n there is ONE coset holding everything, so "A lies inside one coset" is
          automatic.  Levels are now scanned from m = n/2 downward, never m = n.
    """
    A = set(A)
    m = n // 2
    while m >= 2:
        step = n // m
        occ = Counter(i % step for i in A)
        full = sum(1 for c in range(step) if occ.get(c, 0) == m)
        ones = sum(1 for c in range(step) if occ.get(c, 0) == 1)
        part = sum(1 for c in range(step) if 0 < occ.get(c, 0) < m)
        hit = sum(1 for c in range(step) if occ.get(c, 0) > 0)
        if part == 0 and 0 < full < step:
            return f"pullback(m={m})"
        if m >= 4 and full > 0 and part == ones and ones > 0:
            return f"partial(m={m},e={ones})"
        if step >= 2 and (hit == 1 or (hit == 2 and ones == 1)):
            return f"fibre(m={m})"
        m //= 2
    return "generic"


def refine(q, n, k, sigma, seed=0, n_random=16, n_climb=80):
    cell = FastCell(q, n, k, sigma)
    rng = np.random.default_rng(seed)
    best, arg = search_maxB(cell, rng, n_random, n_climb)
    f1, f2 = arg
    bad = cell.bad(f1, f2)
    obs = Counter()
    for d, r in bad.items():
        A = [int(i) for i in cell.idx[r]]
        obs[shape(A, n)] += 1
    ctrl = Counter()
    for _ in range(6):
        g1 = [int(v) for v in rng.integers(0, q, n)]
        g2 = [int(v) for v in rng.integers(0, q, n)]
        for d, r in cell.bad(g1, g2).items():
            ctrl[shape([int(i) for i in cell.idx[r]], n)] += 1
    mdl = five_term_model(q, n, k, sigma)
    calc = {"generic": min(mdl["entropy"], q + 1),
            "pullback": mdl["quotient/partial"],
            "fibre": mdl["fibre"]}
    return cell, best, obs, calc, mdl, ctrl


def main():
    print("THE RIETVELD BENCH -- observed bad-direction classes vs the model's terms")
    print("R_wp = sum|obs-calc| / sum obs over classes; the residual is the difference map.")
    print()
    cells = [(97, 16, 4, 2), (97, 16, 8, 2), (193, 16, 4, 2), (97, 16, 4, 3),
             (193, 16, 6, 3), (257, 16, 4, 2), (97, 16, 6, 2), (113, 16, 4, 2)]
    for (q, n, k, sigma) in cells:
        cell, B, obs, calc, mdl, ctrl = refine(q, n, k, sigma, seed=q * 7 + n)
        gen = obs.get("generic", 0)
        struct = {c: v for c, v in obs.items() if c != "generic"}
        num = abs(gen - calc["generic"])
        num += sum(v for c, v in struct.items())          # model predicts ~0 structured
        rwp = num / max(B, 1)
        print(f"q={q:>4} n={n} k={k} sig={sigma} t={cell.t}   B={B}")
        print(f"    observed classes : generic {gen}"
              + ("".join(f" | {c} {v}" for c, v in sorted(struct.items())) or " | (no structured)"))
        print(f"    model terms      : entropy {calc['generic']:.1f}  "
              f"quotient/partial {calc['pullback']:.1f}  fibre {calc['fibre']:.1f}  "
              f"localized {mdl['localized']:.0f}")
        cs = {c: v for c, v in ctrl.items() if c != "generic"}
        ctot = sum(ctrl.values()) or 1
        print(f"    R_free control   : generic {100*ctrl.get('generic',0)/ctot:.1f}% of "
              f"{ctot} bad directions over 6 RANDOM pairs"
              + ("".join(f" | {c} {v}" for c, v in sorted(cs.items())) or ""))
        exc = B - calc["generic"]
        print(f"    BACKGROUND-SUBTRACTED (the Rietveld pitfall: a high background makes the "
              f"fit measure the background)")
        print(f"      excess over entropy term: {exc:+.1f}   structured obs {sum(struct.values())}"
              f"   -> excess explained by named mechanisms: "
              f"{'yes' if sum(struct.values()) >= exc else 'NO'}")
        print(f"    R_wp = {rwp:.3f}   structured fraction: argmax "
              f"{100*sum(struct.values())/max(B,1):.1f}%  vs random "
              f"{100*sum(cs.values())/ctot:.1f}%")
        print()


if __name__ == "__main__":
    main()
