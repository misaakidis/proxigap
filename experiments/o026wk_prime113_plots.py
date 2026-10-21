#!/usr/bin/env python3
"""
o026wk — do the unexplained zeros at a small prime sit next to the characteristic-zero families?

Prime p = 113 (1 mod 16, not a Fermat prime). Conductor 16, minor D = e1 e4 - e5 on the 8008
six-subsets. Characteristic-zero zeros are the 296 structured sets (o026vu). An accident is a
nonzero minor with D(omega) = 0 mod 113.

Plots, written next to this result in notes/o026_scripts/sporadic_small_prime_20261021/:
  circle_occupancy.png  — how often each 16th root lies in a structured zero, an accident, or a random set
  value_plane.png       — every minor at the principal embedding, log|sigma(D)| against arg
  polar_continuation.png — |f(theta)| for f the power-basis polynomial, theta continued past the roots of unity
  trajectories.png      — f(theta) in the complex plane for one set of each kind

Runtime: a few seconds. The prize is not proved.
"""
import itertools
import math
import os
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import o026vu_conjAB_check as vu

HERE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "notes", "o026_scripts", "sporadic_small_prime_20261021")
N, H, T, P = 16, 8, 6, 113
ODD = [2 * k + 1 for k in range(H)]  # embeddings zeta |-> exp(2 pi i (2k+1) / N)


def eval_poly(c, theta):
    theta = np.asarray(theta, dtype=float)
    z = np.exp(1j * theta)
    acc = np.zeros(np.broadcast(z).shape, dtype=np.complex128)
    zk = np.ones(acc.shape, dtype=np.complex128)
    for ck in c:
        if ck:
            acc = acc + ck * zk
        zk = zk * z
    return acc if theta.shape else complex(acc)


def exact_norm(c):
    """Field norm of sum c_k zeta^k as Res(x^8+1, sum c_k x^k)."""
    # Sylvester of x^8+1 (deg 8) and p of deg < 8. Expand via the companion recurrence:
    # norm = product P(zeta^{odd}). Use integer determinant of multiplication-by-P.
    h = 8
    # columns of multiplication by the element, in the power basis
    cols = []
    for s in range(h):
        col = [0] * h
        for i, ck in enumerate(c):
            if not ck:
                continue
            j = i + s
            if j >= 16:
                j -= 16
            if j >= h:
                col[j - h] -= ck
            else:
                col[j] += ck
        cols.append(col)
    # det
    M = [list(col) for col in cols]
    # Gaussian elimination over ints via fractions
    from fractions import Fraction
    A = [[Fraction(M[i][j]) for j in range(h)] for i in range(h)]
    det = Fraction(1)
    for i in range(h):
        piv = next((r for r in range(i, h) if A[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, h):
            if A[r][i] == 0:
                continue
            f = A[r][i] / A[i][i]
            for j in range(i, h):
                A[r][j] -= f * A[i][j]
    assert det.denominator == 1
    return int(det)


def smallest_odd_prime(n):
    n = abs(int(n))
    if n == 0:
        return 0
    while n % 2 == 0:
        n //= 2
    if n == 1:
        return None
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n


def nearest(T, pool):
    """Points to replace to reach a structured zero: t - |T ∩ S|."""
    best = 6
    for S in pool:
        d = 6 - len(T & S)
        if d < best:
            best = d
            if best == 0:
                break
    return best


def main():
    os.makedirs(HERE, exist_ok=True)
    assert exact_norm([1] + [0] * 7) == 1
    assert exact_norm([1, -1] + [0] * 6) == 2
    paired, cosets = vu.families()
    structured = set(paired) | set(cosets)
    w = vu.root(P)
    pw = [pow(w, k, P) for k in range(H)]

    rows = []
    for comb in itertools.combinations(range(N), T):
        e = vu.build_e(comb)
        D = vu.sub(vu.mul(e[1], e[4]), e[5])
        zero = vu.is_zero(D)
        acc = (not zero) and sum(D[k] * pw[k] for k in range(H)) % P == 0
        kind = "structured" if zero else ("accident" if acc else "generic")
        rows.append((frozenset(comb), D, kind))

    kinds = Counter(r[2] for r in rows)
    assert kinds["structured"] == 296
    accidents = [r for r in rows if r[2] == "accident"]
    print(f"p = {P}, omega = {w}: structured {kinds['structured']}, accidents {kinds['accident']}, generic {kinds['generic']}")

    # distance from each accident to the structured zero set, and the least odd prime of the norm
    dists = []
    least = []
    for Tset, D, kind in accidents:
        dists.append(nearest(Tset, structured))
        nrm = exact_norm(D)
        least.append(smallest_odd_prime(nrm))
    dist_count = Counter(dists)
    least_count = Counter(least)
    print("Johnson distance of accidents to the nearest structured zero:", dict(sorted(dist_count.items())))
    print("least odd prime factor of N(D) for accidents:", dict(sorted((k if k is not None else 0, v) for k, v in least_count.items())))
    only_113 = sum(1 for q in least if q == P)
    smaller = sum(1 for q in least if q is not None and q < P)
    print(f"accidents whose least odd prime factor is 113: {only_113}; whose least is a smaller prime: {smaller}")

    occ = {k: np.zeros(N) for k in ("structured", "accident", "generic")}
    for Tset, D, kind in rows:
        for x in Tset:
            occ[kind][x] += 1
    for k in occ:
        occ[k] /= kinds[k]

    theta = 2 * math.pi * np.arange(N) / N
    fig, ax = plt.subplots(figsize=(6.2, 6.2), subplot_kw={"projection": "polar"})
    ax.plot(theta, occ["generic"], "o-", color="0.65", ms=4, label="generic")
    ax.plot(theta, occ["structured"], "o-", color="tab:blue", ms=5, label="structured zero")
    ax.plot(theta, occ["accident"], "o-", color="tab:red", ms=6, label=f"accident at {P}")
    ax.set_title(f"Share of sets containing each 16th root\np = {P}")
    ax.legend(loc="upper right", bbox_to_anchor=(1.35, 1.1), fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "circle_occupancy.png"), dpi=140)
    plt.close(fig)

    # value plane at the principal embedding, subsample generics
    rng = np.random.default_rng(0)
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    for kind, color, ntake, z in (("generic", "0.75", 900, 1), ("structured", "tab:blue", None, 3), ("accident", "tab:red", None, 4)):
        pts = [(Tset, D) for Tset, D, k in rows if k == kind]
        if ntake and len(pts) > ntake:
            idx = rng.choice(len(pts), ntake, replace=False)
            pts = [pts[i] for i in idx]
        logs, args = [], []
        for Tset, D in pts:
            prin = eval_poly(D, 2 * math.pi / N)
            logs.append(math.log2(abs(prin) + 1e-30))
            args.append(math.atan2(prin.imag, prin.real))
        ax.scatter(args, logs, s=12 if kind != "generic" else 6, c=color, alpha=0.75, zorder=z, label=kind)
    ax.axhline(math.log2(P) / H, color="tab:red", ls="--", lw=0.8, label=f"(1/8) log2 {P}")
    ax.set_xlabel("arg σ(D) at ζ → exp(2πi/16)")
    ax.set_ylabel("log2 |σ(D)|")
    ax.set_title(f"Principal embedding of every minor, p = {P}")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "value_plane.png"), dpi=140)
    plt.close(fig)

    # analytic continuation: one of each kind, plus the accident nearest and farthest from a structured zero
    order = sorted(range(len(accidents)), key=lambda i: dists[i])
    examples = []
    examples.append(next(r for r in rows if r[2] == "structured"))
    examples.append(next(r for r in rows if r[2] == "generic"))
    examples.append(accidents[order[0]])
    if order[-1] != order[0]:
        examples.append(accidents[order[-1]])

    grid = np.linspace(0, 2 * math.pi, 720)
    fig, ax = plt.subplots(figsize=(7.2, 5.2), subplot_kw={"projection": "polar"})
    colors = ["tab:blue", "0.45", "tab:red", "tab:orange"]
    labels = []
    for (Tset, D, kind), color in zip(examples, colors):
        mag = np.abs(eval_poly(D, grid))
        lab = kind if kind != "accident" else f"accident, distance {nearest(Tset, structured)}"
        ax.plot(grid, mag, color=color, lw=1.1, label=lab)
        labels.append(lab)
    for odd in ODD:
        ax.axvline(2 * math.pi * odd / N, color="0.85", lw=0.4)
    ax.set_title("|Σ c_k exp(ikθ)|, continued in θ\nvertical lines: the eight complex embeddings")
    ax.legend(fontsize=7, loc="upper right", bbox_to_anchor=(1.45, 1.05))
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "polar_continuation.png"), dpi=140)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.4, 6.2))
    for (Tset, D, kind), color in zip(examples, colors):
        curve = eval_poly(D, grid)
        lab = kind if kind != "accident" else f"accident, distance {nearest(Tset, structured)}"
        ax.plot(curve.real, curve.imag, color=color, lw=1.0, label=lab)
        emb = np.array([eval_poly(D, 2 * math.pi * odd / N) for odd in ODD])
        ax.scatter(emb.real, emb.imag, s=18, c=color, zorder=3)
    ax.axhline(0, color="0.85", lw=0.5)
    ax.axvline(0, color="0.85", lw=0.5)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("Re f(θ)")
    ax.set_ylabel("Im f(θ)")
    ax.set_title("Analytic continuation of the minor\ndots: values at the roots of unity")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "trajectories.png"), dpi=140)
    plt.close(fig)

    # how close the continued function gets to 0, accidents vs a generic sample
    def min_mod(D):
        return float(np.min(np.abs(eval_poly(D, grid))))

    acc_min = np.array([min_mod(D) for _, D, _ in accidents])
    gen = [D for _, D, k in rows if k == "generic"]
    rng.shuffle(gen)
    gen_min = np.array([min_mod(D) for D in gen[:400]])
    print(f"min_θ |f(θ)| : accidents median {np.median(acc_min):.3f}, generic median {np.median(gen_min):.3f}")
    print(f"wrote plots in {HERE}")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
