"""Pointwise archimedean cancellation for resonance units (Lemma A.5.3.9).

For each *exact* resonance alpha' = u * pi^k * sigma_t(alpha) (associate
test in Z[zeta_s]), measure

  lambda(u)_w = log|alpha'|_w - k log|pi|_w - log|sigma_t alpha|_w

(= log|u|_w exactly) and report ||lambda(u)||_2 vs triangle sum, |k|, s.

Exact path (default, s<=64): reuses verify_resonance_census Ring/orbits.
Sample float path (--sample): odd-part + Bass residual gate only — advisory.

Usage:
  python3 verify_archimedean_cancel.py [s ...]
  python3 verify_archimedean_cancel.py --sample --n 800 128
"""
from __future__ import annotations

import importlib.util
import os
import sys
import time
from collections import defaultdict
from itertools import combinations, combinations_with_replacement

import numpy as np
import sympy as sp

# Exact census helpers
_spec = importlib.util.spec_from_file_location(
    "verify_resonance_census",
    os.path.join(os.path.dirname(__file__), "verify_resonance_census.py"),
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
orbits_exact, Ring = _mod.orbits, _mod.Ring


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def places(s):
    return np.arange(1, s // 2, 2)


def abs_vec(e, s, pl):
    z = np.exp(2j * np.pi * pl[:, None] * np.array(e)[None, :] / s)
    return np.maximum(np.abs(z.sum(axis=1)), 1e-300)


def pi_abs(s, pl):
    return np.maximum(2.0 * np.abs(np.sin(np.pi * pl / s)), 1e-300)


def chord_modsq(e, s, pl):
    ee = np.array(e)
    out = np.full(len(pl), 4.0)
    for i in range(4):
        for j in range(i + 1, 4):
            out += 2.0 * np.cos(2 * np.pi * ((ee[i] - ee[j]) % s) * pl / s)
    return np.maximum(out, 0.0)


def bass_M(s, pl):
    def f(t):
        return np.log(
            np.maximum(2 * np.abs(np.sin(np.pi * ((t * pl) % s) / s)), 1e-300)
        )

    cols = [f(a) - f(1) for a in range(3, s // 2, 2)]
    return np.array(cols).T


def fourier_energy(vec):
    hat = np.fft.rfft(vec - vec.mean())
    power = np.abs(hat) ** 2
    total = float(power.sum()) + 1e-300
    kcut = max(1, len(power) // 4)
    low = float(power[1:kcut].sum()) / total
    return float(vec.mean()), low


def metrics_for_pair(e1, e2, k, t, s, pl, log_pi, M, Mpinv, smin):
    e1t = tuple((ei * t) % s for ei in e1)
    a1 = abs_vec(e1t, s, pl)
    a2 = abs_vec(e2, s, pl)
    lam = np.log(a2) - k * log_pi - np.log(a1)
    la1, la2 = np.log(a1), np.log(a2)
    L2_u = float(np.linalg.norm(lam))
    L2_a = float(np.linalg.norm(la1))
    L2_ap = float(np.linalg.norm(la2))
    L2_kpi = float(np.linalg.norm(k * log_pi))
    tri = L2_ap + L2_kpi + L2_a
    ratio = L2_u / max(tri, 1e-300)
    Linf_u = float(np.max(np.abs(lam)))
    c = np.rint(Mpinv @ lam).astype(int)
    resid = float(np.linalg.norm(lam - M @ c))
    cinf = int(np.max(np.abs(c))) if c.size else 0
    c1 = int(np.sum(np.abs(c)))
    c2 = float(np.linalg.norm(c))
    dc, flow = fourier_energy(lam)
    chord_err = float(np.max(np.abs(chord_modsq(e2, s, pl) - a2**2)))
    return {
        "k": int(k),
        "ak": abs(int(k)),
        "t": int(t),
        "e1": e1,
        "e2": e2,
        "L2_u": L2_u,
        "L2_a": L2_a,
        "L2_ap": L2_ap,
        "L2_kpi": L2_kpi,
        "tri": tri,
        "ratio": ratio,
        "Linf_u": Linf_u,
        "cinf": cinf,
        "c1": c1,
        "c2": c2,
        "resid": resid,
        "flow": flow,
        "dc": dc,
        "chord_err": chord_err,
        "L2_over_smin_c2": L2_u / max(smin * c2, 1e-15),
    }


def report(s, rows, smin, rank, pl):
    log_s = float(np.log(s))
    sqrt_s = float(np.sqrt(s))
    print(
        f"\n=== s={s}: places={len(pl)} rank={rank} smin={smin:.4f} "
        f"resonant={len(rows)} ==="
    )
    if not rows:
        return None

    def col(key):
        return np.array([r[key] for r in rows], dtype=float)

    aks = col("ak")
    L2u, L2a, L2ap, L2kpi = col("L2_u"), col("L2_a"), col("L2_ap"), col("L2_kpi")
    tri, ratio, Linf = col("tri"), col("ratio"), col("Linf_u")
    cinf, c1, c2 = col("cinf"), col("c1"), col("c2")
    flow, resid = col("flow"), col("resid")

    polylog_pred = (aks + 1) * log_s
    sqrt_pred = (aks + 1) * sqrt_s

    print(
        f"  Bass float: max resid={resid.max():.2e}  "
        f"||c||_∞ max={int(cinf.max())} mean={cinf.mean():.2f}  "
        f"||c||_1 max={int(c1.max())} median={np.median(c1):.0f}"
    )
    print(
        f"  ||λ(u)||_2:  median={np.median(L2u):.4f} mean={L2u.mean():.4f} "
        f"max={L2u.max():.4f}"
    )
    print(
        f"  ||λ(u)||_∞:  median={np.median(Linf):.4f} max={Linf.max():.4f}"
    )
    print(
        f"  ||λ(α)||_2:  median={np.median(L2a):.3f} max={L2a.max():.3f}  "
        f"||λ(α')||_2: median={np.median(L2ap):.3f}  "
        f"||kλ(π)||_2: median={np.median(L2kpi):.3f}"
    )
    print(
        f"  triangle: median={np.median(tri):.3f} max={tri.max():.3f}  "
        f"cancel_ratio: median={np.median(ratio):.4e} "
        f"max={ratio.max():.4e}"
    )
    print(
        f"  ||λ(u)||_2 / ((|k|+1) log s): median="
        f"{np.median(L2u / np.maximum(polylog_pred, 1e-15)):.4f} "
        f"max={(L2u / np.maximum(polylog_pred, 1e-15)).max():.4f}"
    )
    print(
        f"  ||λ(u)||_2 / ((|k|+1) √s):     median="
        f"{np.median(L2u / np.maximum(sqrt_pred, 1e-15)):.4e} "
        f"max={(L2u / np.maximum(sqrt_pred, 1e-15)).max():.4e}"
    )
    print(
        f"  ||λ(u)||_2 / √s: median={np.median(L2u / sqrt_s):.4e}  "
        f"||λ(α)||_2 / √s: median={np.median(L2a / sqrt_s):.4f}"
    )
    print(
        f"  Fourier low-mode frac of λ(u): median={np.median(flow):.3f} "
        f"mean={flow.mean():.3f}"
    )
    print(
        f"  chord formula max|err|: {max(r['chord_err'] for r in rows):.2e}"
    )

    by_k = defaultdict(list)
    for r in rows:
        by_k[r["ak"]].append(r)
    print("  by |k|:  n  med||λ(u)||_2  max||λ(u)||_2  med_ratio  med||c||_1  "
          "med_tri  med/((|k|+1)log)")
    for ak in sorted(by_k):
        rs = by_k[ak]
        lu = [r["L2_u"] for r in rs]
        rr = [r["ratio"] for r in rs]
        mc1 = [r["c1"] for r in rs]
        mt = [r["tri"] for r in rs]
        pred = (ak + 1) * log_s
        print(
            f"    |k|={ak:2d}: n={len(rs):3d}  L2u_med={np.median(lu):8.4f} "
            f"L2u_max={max(lu):8.4f}  ratio={np.median(rr):.3e}  "
            f"|c|_1={np.median(mc1):5.1f}  tri={np.median(mt):8.3f}  "
            f"L2u/pred={np.median(lu) / pred:.4f}"
        )

    worst = sorted(rows, key=lambda r: -r["L2_u"])[:5]
    print("  worst ||λ(u)||_2:")
    for r in worst:
        print(
            f"    |k|={r['ak']} L2u={r['L2_u']:.4f} Linf={r['Linf_u']:.4f} "
            f"|c|_∞={r['cinf']} |c|_1={r['c1']} ratio={r['ratio']:.3e} "
            f"e1={r['e1']} e2={r['e2']} t={r['t']}"
        )

    return {
        "s": s,
        "n": len(rows),
        "med_L2u": float(np.median(L2u)),
        "max_L2u": float(L2u.max()),
        "med_ratio": float(np.median(ratio)),
        "max_ratio": float(ratio.max()),
        "med_L2u_over_klog": float(
            np.median(L2u / np.maximum(polylog_pred, 1e-15))
        ),
        "max_L2u_over_klog": float(
            (L2u / np.maximum(polylog_pred, 1e-15)).max()
        ),
        "med_L2u_over_ksqrt": float(
            np.median(L2u / np.maximum(sqrt_pred, 1e-15))
        ),
        "max_L2u_over_ksqrt": float(
            (L2u / np.maximum(sqrt_pred, 1e-15)).max()
        ),
        "med_L2a_over_sqrt": float(np.median(L2a / sqrt_s)),
        "max_cinf": int(cinf.max()),
        "med_c1": float(np.median(c1)),
        "max_c1": int(c1.max()),
        "max_Linf": float(Linf.max()),
    }


def analyze_exact(s):
    """Exact associate resonances via census Ring."""
    t0 = time.time()
    print(f"\n[exact] enumerating orbits/norms at s={s}...", flush=True)
    R = Ring(s)
    x = sp.symbols("x")
    by_orb = {}
    for e in orbits_exact(s):
        N = abs(int(sp.resultant(R.Phi.as_expr(), sum(x**k for k in e))))
        if N:
            by_orb[e] = N
    classes = defaultdict(list)
    for e, N in by_orb.items():
        odd = N >> ((N & -N).bit_length() - 1)
        if odd > 1:
            classes[odd].append(e)

    pl = places(s)
    M = bass_M(s, pl)
    Mpinv = np.linalg.pinv(M)
    smin = float(np.linalg.svd(M, compute_uv=False)[-1])
    rank = M.shape[1]
    log_pi = np.log(pi_abs(s, pl))

    rows = []
    cands = 0
    for odd, v in classes.items():
        if len(v) < 2:
            continue
        for e1, e2 in combinations(sorted(v), 2):
            cands += 1
            N1, N2 = by_orb[e1], by_orb[e2]
            k = ((N2 & -N2).bit_length()) - ((N1 & -N1).bit_length())
            t = R.associate_twist(e1, e2, k)
            if t is None:
                continue
            rows.append(
                metrics_for_pair(e1, e2, k, t, s, pl, log_pi, M, Mpinv, smin)
            )
    print(
        f"[exact] s={s}: orbits={len(by_orb)} candidates={cands} "
        f"resonant={len(rows)} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return report(s, rows, smin, rank, pl)


def orbit_reps_float(s):
    seen, reps = set(), []
    odds = list(range(1, s, 2))
    for e in combinations_with_replacement(range(s), 4):
        if is_forced(e, s):
            continue
        canon = min(tuple(sorted((ei * t) % s for ei in e)) for t in odds)
        if canon not in seen:
            seen.add(canon)
            reps.append(canon)
    return reps


def sample_reps(s, n, seed=0):
    rng = np.random.default_rng(seed)
    out, attempts = [], 0
    while len(out) < n and attempts < n * 100:
        attempts += 1
        e = tuple(sorted(rng.integers(0, s, 4).tolist()))
        if not is_forced(e, s):
            out.append(e)
    return out


def norm_float(e, s, pl):
    return float(np.prod(abs_vec(e, s, pl) ** 2))


def odd_part_approx(Nfloat):
    if Nfloat <= 0:
        return 1.0, 0
    v2 = 0
    while Nfloat > 1.5 and v2 < 200:
        Ni = round(Nfloat)
        if Ni > 0 and Ni % 2 == 0 and abs(Nfloat - Ni) < 0.05 * (Ni + 1):
            Nfloat = Ni / 2.0
            v2 += 1
        else:
            break
    return Nfloat, v2


def analyze_float(s, reps, resid_gate=1e-4, rel_gate=1e-6):
    """Advisory float path: odd-part classes + Bass residual gate."""
    t0 = time.time()
    pl = places(s)
    M = bass_M(s, pl)
    Mpinv = np.linalg.pinv(M)
    smin = float(np.linalg.svd(M, compute_uv=False)[-1])
    rank = M.shape[1]
    log_pi = np.log(pi_abs(s, pl))

    by = {}
    for e in reps:
        Nf = norm_float(e, s, pl)
        odd_f, v2 = odd_part_approx(Nf)
        odd_key = int(round(odd_f)) if odd_f < 1e15 else int(odd_f)
        by[e] = (odd_key, v2)

    classes = defaultdict(list)
    for e, (odd, _) in by.items():
        if odd > 1:
            classes[odd].append(e)

    rows = []
    for odd, v in classes.items():
        if len(v) < 2:
            continue
        for e1, e2 in combinations(sorted(v), 2):
            _, v1 = by[e1]
            _, v2 = by[e2]
            k = v2 - v1
            best = None
            for t in range(1, s, 2):
                m = metrics_for_pair(
                    e1, e2, k, t, s, pl, log_pi, M, Mpinv, smin
                )
                if best is None or m["resid"] < best["resid"]:
                    best = m
            if best is None:
                continue
            # absolute + relative residual gate
            if best["resid"] > resid_gate and best["resid"] > rel_gate * max(
                best["L2_u"], 1.0
            ):
                continue
            # require λ ≈ Mc in the sense resid << ||λ|| or torsion
            if best["L2_u"] > 1e-6 and best["resid"] > 0.01 * best["L2_u"]:
                continue
            rows.append(best)
    print(
        f"[float] s={s}: orbits={len(reps)} resonant≈{len(rows)} "
        f"[{time.time()-t0:.0f}s]",
        flush=True,
    )
    return report(s, rows, smin, rank, pl)


def print_cross(summaries):
    print("\n=== cross-s summary ===")
    print(
        f"{'s':>4} {'n':>4} {'med||λu||2':>11} {'max||λu||2':>11} "
        f"{'med/klog':>10} {'max/klog':>10} {'max/k√s':>10} "
        f"{'med||α||/√s':>12} {'max|c|∞':>8}"
    )
    for sm in summaries:
        if not sm:
            continue
        print(
            f"{sm['s']:4d} {sm['n']:4d} {sm['med_L2u']:11.4f} "
            f"{sm['max_L2u']:11.4f} {sm['med_L2u_over_klog']:10.4f} "
            f"{sm['max_L2u_over_klog']:10.4f} "
            f"{sm['max_L2u_over_ksqrt']:10.4e} "
            f"{sm['med_L2a_over_sqrt']:12.4f} {sm['max_cinf']:8d}"
        )


def main(argv):
    sample = False
    n_sample = 800
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--sample":
            sample = True
            i += 1
        elif argv[i] == "--n":
            n_sample = int(argv[i + 1])
            i += 2
        else:
            args.append(int(argv[i]))
            i += 1

    summaries = []
    if sample:
        ss = args or [128]
        for s in ss:
            reps = sample_reps(s, n_sample, seed=s)
            print(f"(sample {len(reps)} tuples at s={s})")
            summaries.append(analyze_float(s, reps))
    else:
        ss = args or [16, 32, 64]
        for s in ss:
            if s >= 128:
                print(f"s={s}: use --sample for float advisory path")
                continue
            summaries.append(analyze_exact(s))
    print_cross(summaries)


if __name__ == "__main__":
    main(sys.argv[1:])
