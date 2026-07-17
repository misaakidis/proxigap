"""Link A T-B: stratification law + predict-then-run at p=353.

PREDICTION (also recorded in linkA_quenched_transfer.md BEFORE this run):
  p=353 has v2(p-1)=5, accident-free, same stratum as p=97 (quarter ON).
  Predicted Lambda histogram on NW=300 fiber-x4 words (seed 7), copied
  from p=97 empirical:

    {70:8, 84:14, 86:24, 94:46, 98:22, 102:58, 106:26, 110:27,
     114:41, 118:20, 122:14}

  mean≈102.2, mode=102, P(122)≈4.7%, P(<=78)≈2.7%.
  Pass: TV < 0.12 vs prediction; mode in high band; cap mass >=8;
        P(<=78) < 0.15.
"""
from __future__ import annotations

from collections import Counter

import numpy as np

from verify_linkA2 import lam_set
from verify_linkA_pairLA import fiber_setup, find_i

N = 16
NW = 300
SEED = 7

# Prediction locked before the 353 run (p=97 empirical, v2=5 class).
PRED_HIST = {
    70: 8, 84: 14, 86: 24, 94: 46, 98: 22, 102: 58,
    106: 26, 110: 27, 114: 41, 118: 20, 122: 14,
}
assert sum(PRED_HIST.values()) == NW


def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def classify_sectors(r, D, p, info):
    i = find_i(p)
    L = lam_set(r, D, p, 5, 1)
    fibers = {info[j]["v"]: [] for j in range(4)}
    for idx, x in enumerate(D):
        fibers[pow(x, 4, p)].append(idx)
    fvals = [info[j]["v"] for j in range(4)]
    nE = nM = nQ = nO = 0
    for c in L:
        A = [
            idx
            for idx, x in enumerate(D)
            if sum(pow(x, k, p) * c[k] for k in range(len(c))) % p
            == int(r[idx])
        ]
        Z, types = [], []
        for v in fvals:
            idxs = [j for j in fibers[v] if j in A]
            Z.append(len(idxs))
            if len(idxs) == 2:
                x, y = D[idxs[0]], D[idxs[1]]
                types.append("A" if (x + y) % p == 0 else "Q")
            else:
                types.append("-")
        Zs = tuple(sorted(Z))
        even = len(c) >= 5 and c[1] == 0 and c[3] == 0
        if even:
            nE += 1
        elif Zs == (0, 2, 2, 2) and types.count("A") == 1 and types.count("Q") == 2:
            nM += 1
        elif Zs == (1, 1, 2, 2) and types.count("Q") == 2:
            nQ += 1
        else:
            nO += 1
    return len(L), nE, nM, nQ, nO


def histogram(p: int, nw: int = NW, seed: int = SEED):
    D, _, info, _ = fiber_setup(p)
    rng = np.random.default_rng(seed)
    hist = Counter()
    sectors = []
    for _ in range(nw):
        fdict = {}
        r = np.zeros(N, dtype=np.int64)
        for idx, x in enumerate(D):
            key = pow(x, 4, p)
            fdict.setdefault(key, int(rng.integers(0, p)))
            r[idx] = fdict[key]
        nL, nE, nM, nQ, nO = classify_sectors(r, D, p, info)
        hist[nL] += 1
        X = (56 - nE) / 3 if (56 - nE) % 3 == 0 else None
        sectors.append((nL, nE, nM, nQ, nO, X))
    return hist, sectors


def total_variation(h1: dict, h2: dict, n: int) -> float:
    keys = set(h1) | set(h2)
    return 0.5 * sum(abs(h1.get(k, 0) - h2.get(k, 0)) for k in keys) / n


def main():
    print("=== T-B stratification / p=353 predict-then-run ===")
    p = 353
    assert v2(p - 1) == 5, v2(p - 1)
    print(f"PREDICTION locked (from p=97, v2=5 class): {dict(sorted(PRED_HIST.items()))}")
    print(f"  mean={sum(k*v for k,v in PRED_HIST.items())/NW:.2f} "
          f"mode={max(PRED_HIST, key=PRED_HIST.get)} "
          f"P(122)={PRED_HIST[122]/NW:.3f} "
          f"P(<=78)={sum(v for k,v in PRED_HIST.items() if k<=78)/NW:.3f}")

    print(f"\nRunning p={p}, NW={NW}, seed={SEED} ...")
    hist, sectors = histogram(p, NW, SEED)
    h = dict(sorted(hist.items()))
    mean = sum(k * v for k, v in h.items()) / NW
    mode = max(h, key=h.get)
    p122 = h.get(122, 0) / NW
    p_lo = sum(v for k, v in h.items() if k <= 78) / NW
    tv = total_variation(PRED_HIST, h, NW)

    print(f"[FACT-C] p=353 hist: {h}")
    print(f"  mean={mean:.2f} mode={mode} P(122)={p122:.3f} P(<=78)={p_lo:.3f}")
    print(f"  TV vs prediction: {tv:.4f} (pass < 0.12)")

    # Sector sanity on a few words
    formula_ok = sum(
        1 for nL, nE, nM, nQ, nO, X in sectors if nL == nE + nM + nQ + nO
    )
    print(f"  L=E+M+Q+O: {formula_ok}/{NW}")
    print(f"  M dist: {Counter(s[2] for s in sectors)}")
    print(f"  Q dist: {Counter(s[3] for s in sectors)}")
    print(f"  X dist: {Counter(s[5] for s in sectors)}")

    # Bin-wise deltas
    print("  bin deltas (obs - pred):")
    for k in sorted(set(PRED_HIST) | set(h)):
        d = h.get(k, 0) - PRED_HIST.get(k, 0)
        if d:
            print(f"    Lambda={k}: {d:+d}")

    mode_ok = mode in {94, 98, 102, 106, 110, 114}
    cap_ok = h.get(122, 0) >= 8
    floor_ok = p_lo < 0.15
    tv_ok = tv < 0.12
    passed = mode_ok and cap_ok and floor_ok and tv_ok

    print(f"\n  checks: mode_ok={mode_ok} cap_ok={cap_ok} "
          f"floor_ok={floor_ok} tv_ok={tv_ok}")
    if passed:
        print("VERDICT: PASS — p=353 matches v2=5 stratum prediction.")
    else:
        print("VERDICT: FAIL — contradiction vs prediction:")
        if not tv_ok:
            print(f"  HEADLINE: TV={tv:.4f} >= 0.12")
        if not mode_ok:
            print(f"  HEADLINE: mode={mode} outside high band")
        if not cap_ok:
            print(f"  HEADLINE: cap mass {h.get(122,0)} < 8")
        if not floor_ok:
            print(f"  HEADLINE: P(<=78)={p_lo:.3f} >= 0.15 (floor-like)")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
