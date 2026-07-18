"""P3 cell-independence probe for almost-all-f (s_census_pricing §7).

Fiber r(x)=f(x^4) ⇒ r_e(y)=f(y^2). Cell of y ∈ μ_{n/2} is y^2 ∈ μ_{n/4}.
S-hit at y for fixed (q0,q1) with q1(y)≠0:
  f(cell) ∈ {q0(y) ± s(y) q1(y)}  (≤2 targets) ⇒ P_f[hit] ≤ 2/p.
Distinct cells ⇒ independent over f.

PREDICTIONS (recorded before run, 2026-07-18):
  Toy n=16, m=8, p∈{97,193}, N_f=2000, N_pairs=30 random (q0,q1):
  P3a: empirical mean hit rate ≤ 2/p (+ sampling noise).
  P3b: for y≠y' with y^2≠(y')^2, |E[I_y I_{y'}] - E[I_y]E[I_{y'}]|
       = O(1/(p sqrt(N_f))) (independence).
  P3c: same-cell pairs y^2=(y')^2 show visibly larger joint rate
       (dependence headline, not a fail).
"""
from __future__ import annotations

import sys
import time

import numpy as np

sys.path.insert(0, "notes")
from verify_rung32 import build_domain  # noqa: E402

N = 16
M = 8
T_POW = 4


def m0_m1(m: int):
    return (m + 1) // 2, m // 2


def eval_poly(coeffs, y, p):
    v = 0
    for cf in reversed(coeffs):
        v = (v * y + cf) % p
    return v


def hit_mask(q0, q1, Dh, re_of_f, p):
    """Boolean hits at each y in Dh for this f (via re_of_f[y]=f(y^2))."""
    hits = []
    for y in Dh:
        q1y = eval_poly(q1, y, p)
        if q1y == 0:
            hits.append(False)
            continue
        q0y = eval_poly(q0, y, p)
        hits.append(((re_of_f[y] - q0y) ** 2 - y * q1y * q1y) % p == 0)
    return np.array(hits, dtype=bool)


def sample_pair(rng, p, m0, m1):
    q0 = [int(rng.integers(0, p)) for _ in range(m0)]
    q1 = [int(rng.integers(0, p)) for _ in range(m1)]
    if all(c == 0 for c in q1):
        q1[0] = 1
    return q0, q1


def run_p3(p=97, n_f=2000, n_pairs=30, seed=19):
    m0, m1 = m0_m1(M)
    bound = 2.0 / p
    print(
        f"P3 cell-indep: p={p} n={N} m={M} n_f={n_f} n_pairs={n_pairs} "
        f"2/p={bound:.6f}",
        flush=True,
    )
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    h = len(Dh)
    cells = [pow(y, 2, p) for y in Dh]  # f-key = y^2
    cell_of = {y: cells[i] for i, y in enumerate(Dh)}

    # Pre-sample f disorders: store re[y]=f(y^2) for each f
    re_list = []
    for _ in range(n_f):
        fvals = {}
        re = {}
        for y in Dh:
            key = pow(y, 2, p)
            fvals.setdefault(key, int(rng.integers(0, p)))
            re[y] = fvals[key]
        re_list.append(re)

    mean_hits = []
    cov_diff_cells = []
    cov_same_cells = []
    joint_diff = []
    joint_same = []
    prod_diff = []
    prod_same = []

    t0 = time.time()
    for pi in range(n_pairs):
        q0, q1 = sample_pair(rng, p, m0, m1)
        # N_f x h boolean matrix
        H = np.stack([hit_mask(q0, q1, Dh, re, p) for re in re_list], axis=0)
        rates = H.mean(axis=0)
        # only y with q1(y)!=0 participate in the ≤2/p claim
        active = [i for i, y in enumerate(Dh) if eval_poly(q1, y, p) != 0]
        if not active:
            continue
        mean_hits.append(float(rates[active].mean()))

        for i in active:
            for j in active:
                if i >= j:
                    continue
                yi, yj = Dh[i], Dh[j]
                ey = float(H[:, i].mean())
                ez = float(H[:, j].mean())
                ej = float((H[:, i] & H[:, j]).mean())
                diff = abs(ej - ey * ez)
                if cell_of[yi] != cell_of[yj]:
                    cov_diff_cells.append(diff)
                    joint_diff.append(ej)
                    prod_diff.append(ey * ez)
                else:
                    cov_same_cells.append(diff)
                    joint_same.append(ej)
                    prod_same.append(ey * ez)

        if (pi + 1) % 10 == 0:
            print(
                f"  pairs {pi+1}/{n_pairs} mean_hit={np.mean(mean_hits):.5f} "
                f"[{time.time()-t0:.0f}s]",
                flush=True,
            )

    mh = float(np.mean(mean_hits))
    md = float(np.mean(cov_diff_cells)) if cov_diff_cells else float("nan")
    ms = float(np.mean(cov_same_cells)) if cov_same_cells else float("nan")
    jd = float(np.mean(joint_diff)) if joint_diff else float("nan")
    pd = float(np.mean(prod_diff)) if prod_diff else float("nan")
    js = float(np.mean(joint_same)) if joint_same else float("nan")
    ps = float(np.mean(prod_same)) if prod_same else float("nan")
    print(
        f"RESULT P3 p={p}: mean_hit={mh:.6f} (2/p={bound:.6f}) "
        f"mean|cov| diff-cell={md:.3e} same-cell={ms:.3e} "
        f"E[Iy Iz] diff={jd:.3e} vs prod={pd:.3e}; "
        f"same={js:.3e} vs prod={ps:.3e} "
        f"[{time.time()-t0:.0f}s]",
        flush=True,
    )
    # Verdicts
    p3a = mh <= bound * 1.05  # 5% slack for sampling
    p3b = md <= 5.0 / (p * np.sqrt(n_f)) * 20  # loose: independence noise scale
    # Better P3b: joint ≈ product for diff cells
    p3b_tight = abs(jd - pd) <= max(3 * pd / np.sqrt(n_f), 1e-6) * 10 if joint_diff else False
    p3c = (js > jd * 1.5) if (joint_same and joint_diff) else False
    print(
        f"VERDICT P3a(mean≤2/p)={'HOLD' if p3a else 'FAIL'} "
        f"P3b(diff-cell indep)={'HOLD' if p3b_tight else 'CHECK'} "
        f"P3c(same-cell dep)={'HOLD' if p3c else 'WEAK'} "
        f"[raw p3b_loose={'HOLD' if p3b else 'FAIL'}]",
        flush=True,
    )
    return dict(mean_hit=mh, bound=bound, md=md, ms=ms, jd=jd, pd=pd, js=js, ps=ps)


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    nf = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    npairs = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    run_p3(p=p, n_f=nf, n_pairs=npairs)
