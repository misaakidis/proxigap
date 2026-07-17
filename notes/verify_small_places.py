"""S1 falsification: small-place counts vs ||log|alpha|||_2 for weight-4 sums.

Lemma A.5.3.9 / strategy S1 asks whether #{w : |alpha|_w < s^{-delta}} = O(1)
implies ||lambda(alpha)||_2 = O(log s).  This script shows:

  (i)  #{w : |alpha|_w < s^{-1}} is indeed O(1) (max <= 1 at s<=64 exhaustive;
       samples at 128, 256);
  (ii) #{w : |alpha|_w < c} for fixed c in (0,1] grows as Theta(s);
  (iii)||log|alpha|||_2 ~ Theta(sqrt(s)), dominated by bulk |alpha|=Theta(1)
       places — already for the constant sum alpha=4 (zero small places).

So (i) holds but does NOT kill the sqrt(s) in A.5.3.8/9; the controlling
quantity is the bulk log-profile, not the Myerson dips.

Usage: python3 verify_small_places.py [s ...]
       python3 verify_small_places.py --sample 128 256
"""
from __future__ import annotations

import sys
from collections import Counter
from itertools import combinations_with_replacement

import numpy as np


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def places(s):
    return np.arange(1, s // 2, 2)


def make_z(s, pl):
    return np.exp(2j * np.pi * pl[:, None] * np.arange(s)[None, :] / s)


def mods(e, z):
    return np.maximum(np.abs(z[:, list(e)].sum(axis=1)), 1e-30)


def orbit_reps(s):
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
    out = []
    attempts = 0
    while len(out) < n and attempts < n * 80:
        attempts += 1
        e = tuple(sorted(rng.integers(0, s, 4).tolist()))
        if not is_forced(e, s):
            out.append(e)
    return out


def analyze(s, reps, deltas=(0.5, 1.0, 1.5, 2.0), fixed_c=(1.0, 0.5, 0.25, 0.1)):
    pl = places(s)
    z = make_z(s, pl)
    nplaces = len(pl)
    f4 = 4 * np.sin(np.pi / s) ** 2
    print(
        f"\n=== s={s}: nplaces={nplaces} orbits={len(reps)} "
        f"f4={f4:.3e} ==="
    )

    # Constant sum alpha=4: zero small places, L2 = Theta(sqrt(s))
    e4 = (0, 0, 0, 0)
    assert not is_forced(e4, s)
    L2_const = float(np.linalg.norm(np.log(mods(e4, z))))
    L2_theory = (nplaces**0.5) * np.log(4)
    print(
        f"  constant alpha=4: ||lambda||_2={L2_const:.4f} "
        f"(sqrt(r) log 4={L2_theory:.4f}); "
        f"#{{|a|<s^{{-1}}}}={int(np.sum(mods(e4, z) < s ** (-1)))}"
    )

    counts = {d: [] for d in deltas}
    fixed = {c: [] for c in fixed_c}
    near_my, log_l2 = [], []
    hist_d1 = Counter()

    for e in reps:
        m = mods(e, z)
        logs = np.log(m)
        log_l2.append(float(np.linalg.norm(logs)))
        near_my.append(int(np.sum(m < 2 * f4)))
        for d in deltas:
            counts[d].append(int(np.sum(m < s ** (-d))))
        for c in fixed_c:
            fixed[c].append(int(np.sum(m < c)))
        hist_d1[int(np.sum(m < s ** (-1.0)))] += 1

    for d in deltas:
        arr = np.array(counts[d])
        print(
            f"  |a|<s^{{-{d}}}: max={arr.max()} mean={arr.mean():.3f} "
            f"p95={np.percentile(arr, 95):.1f} frac>0={(arr > 0).mean():.4f}"
        )
    for c in fixed_c:
        arr = np.array(fixed[c])
        print(
            f"  |a|<{c}: max={arr.max()} mean={arr.mean():.2f} "
            f"mean/s={arr.mean() / s:.4f} max/s={arr.max() / s:.4f}"
        )
    arr = np.array(near_my)
    print(f"  |a|<2 f4: max={arr.max()} mean={arr.mean():.4f}")
    L2 = np.array(log_l2)
    print(
        f"  ||log|a|||_2: mean={L2.mean():.3f} max={L2.max():.3f} "
        f"mean/sqrt(r)={L2.mean() / nplaces**0.5:.3f} "
        f"(sqrt(r) log4={L2_theory:.2f}; 2 log s={2 * np.log(s):.2f})"
    )
    print(f"  hist #places |a|<s^{{-1}}: {dict(sorted(hist_d1.items()))}")

    # Norm-only upper bound on m = #{|a|<s^{-1}} from |N|>=1, |a|<=4 else
    r = nplaces
    mmax = r * np.log(16) / (2 * np.log(s) + np.log(16))
    print(f"  norm-only upper bound on #{{|a|<s^{{-1}}}}: m <= {mmax:.1f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    sample_mode = False
    if args and args[0] == "--sample":
        sample_mode = True
        args = args[1:]
    ss = [int(a) for a in args] or [16, 32, 64]
    for s in ss:
        if sample_mode or s > 64:
            analyze(s, sample_reps(s, 4000 if s <= 128 else 2500))
        else:
            analyze(s, orbit_reps(s))
