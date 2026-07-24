#!/usr/bin/env python3
r"""U-statistic / Hoeffding probes for HC₂ kurtosis.

G = histogram of φ(S)=(Σa,Σa²) over m-subsets S⊂μ_n. Fourth-moment excess
is 4-fold collision counting. Intersection conditioning:

  η_k := P(φ(S)=φ(T) | |S∩T|=k)

reduces to: for I=S∩T, |I|=k, and disjoint A,B ⊂ μ_n\I of size r=m−k,
  η_k = P(φ(A)=φ(B)).

Exact per frozen I via fibre DP on the complement; MC over I.
Hoeffding-type read: η_k − 1/p² is the order-2 kernel at intersection k;
Wick/HC₂ cares that these kernels stay small for k≪m under F<0.9 off SOFT.

Also: 4-wise MC collision rate vs independent-pair prediction.
"""
from __future__ import annotations

import math
import sys
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, mu_n


RNG = np.random.default_rng(1)


def phi_idx(H: np.ndarray, H2: np.ndarray, p: int, idx: np.ndarray) -> tuple[int, int]:
    return int(H[idx].sum() % p), int(H2[idx].sum() % p)


def eta_disjoint_mc(rem: list[int], p: int, r: int, trials: int) -> float:
    """P(φ(A)=φ(B)) for ordered disjoint r-subsets A,B of rem."""
    if r == 0:
        return 1.0
    nrem = len(rem)
    if 2 * r > nrem:
        return 0.0
    H = np.asarray(rem, dtype=np.int64)
    H2 = (H * H) % p
    # exact if small
    n_ord = comb(nrem, r) * comb(nrem - r, r)
    if n_ord <= 6000:
        same = 0
        for A in combinations(range(nrem), r):
            left = [i for i in range(nrem) if i not in set(A)]
            phA = phi_idx(H, H2, p, np.array(A))
            for B in combinations(left, r):
                if phi_idx(H, H2, p, np.array(B)) == phA:
                    same += 1
        return same / n_ord
    same = 0
    for _ in range(trials):
        idx = RNG.choice(nrem, size=2 * r, replace=False)
        if phi_idx(H, H2, p, idx[:r]) == phi_idx(H, H2, p, idx[r:]):
            same += 1
    return same / trials


def eta_for_I(H: list[int], I: list[int], p: int, m: int, trials: int) -> float:
    """P(φ(A)=φ(B)) for disjoint r-subsets of H\\I, r=m-|I|."""
    r = m - len(I)
    rem = [a for a in H if a not in set(I)]
    return eta_disjoint_mc(rem, p, r, trials=trials)


def eta_profile(
    p: int, n: int, m: int, n_I: int = 48, trials_ab: int = 1500
) -> dict[int, float]:
    H = [int(x) for x in mu_n(p, n)]
    out: dict[int, float] = {}
    for k in range(m + 1):
        r = m - k
        if k == m:
            out[k] = 1.0
            continue
        if comb(n, k) <= n_I:
            Is = list(combinations(H, k)) if k > 0 else [()]
        else:
            Is = []
            for _ in range(n_I):
                pick = RNG.choice(n, size=k, replace=False)
                Is.append(tuple(int(H[i]) for i in pick))
        etas = [eta_for_I(H, list(I), p, m, trials=trials_ab) for I in Is]
        out[k] = float(np.mean(etas))
    return out


def pair_N(n: int, m: int, k: int) -> int:
    """# ordered pairs (S,T) with |S∩T|=k."""
    return comb(n, m) * comb(m, k) * comb(n - m, m - k)


def moments_from_G(G: np.ndarray) -> dict:
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2 / lam
    k4_ratio = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")
    C = float(G.sum())
    sumG2 = float(np.sum(G * G))
    sumG4 = float(np.sum(G ** 4))
    return dict(
        lam=lam, F=F, k4_ratio=k4_ratio, C=C,
        sumG2=sumG2, sumG4=sumG4,
        coll2=(sumG2 - C) / (C * C),  # P(φS=φT, S≠T) approx with replacement bias
    )


def reconstruct_coll2(n: int, m: int, p: int, eta: dict[int, float]) -> float:
    """Σ_{S≠T} 1_{φS=φT} / C² from η_k."""
    C = comb(n, m)
    s = 0.0
    for k, ek in eta.items():
        Nk = pair_N(n, m, k)
        # N_k includes S=T when k=m: exactly C of those
        if k == m:
            s += (Nk - C) * ek  # should be 0 contribution from distinct; N_m=C
        else:
            s += Nk * ek
    return s / (C * C)


def fourwise_mc(p: int, n: int, m: int, trials: int = 20000) -> dict:
    """MC: P(all four φ equal) for random distinct-ish m-subsets."""
    H = np.array(mu_n(p, n), dtype=np.int64)
    H2 = (H * H) % p

    def phi_of(idx: np.ndarray) -> tuple[int, int]:
        s1 = int(H[idx].sum() % p)
        s2 = int(H2[idx].sum() % p)
        return s1, s2

    same4 = 0
    same_pair_sum = 0.0
    for _ in range(trials):
        # four independent uniform m-subsets (with replacement of subsets)
        ph = []
        for _t in range(4):
            idx = RNG.choice(n, size=m, replace=False)
            ph.append(phi_of(idx))
        if ph[0] == ph[1] == ph[2] == ph[3]:
            same4 += 1
        # pair collision indicators among C(4,2)=6 pairs
        pc = 0
        for i in range(4):
            for j in range(i + 1, 4):
                if ph[i] == ph[j]:
                    pc += 1
        same_pair_sum += pc / 6.0

    p4 = same4 / trials
    p2 = same_pair_sum / trials
    # Independent-pair / Wick-ish baselines
    return dict(
        p4=p4,
        p2=p2,
        p4_ind=p2**3,  # crude
        p4_unif=1.0 / (p * p) ** 3,
        ratio_ind=p4 / (p2**3) if p2 > 0 else float("nan"),
        ratio_unif=p4 * (p * p) ** 3,
    )


def cell_ustat(p: int, n: int, m: int, n_I: int = 32, four_trials: int = 12000) -> dict:
    G = fibre_dp(p, n, m)
    mom = moments_from_G(G)
    eta = eta_profile(p, n, m, n_I=n_I, trials_ab=2000)
    coll2_rec = reconstruct_coll2(n, m, p, eta)
    # exact P(φS=φT) including S=T
    C = mom["C"]
    p_collide = mom["sumG2"] / (C * C)
    p_unif = 1.0 / (p * p)
    # χ²-style excess of η over uniform
    excess = {k: eta[k] - p_unif for k in eta}
    # weight excess by pair mass (exclude k=m)
    wsum = 0.0
    wex = 0.0
    for k in range(m):
        w = pair_N(n, m, k) / (C * C)
        wsum += w
        wex += w * (eta[k] - p_unif)
    four = fourwise_mc(p, n, m, trials=four_trials)
    # mid-k focus: k near m/2
    mid = m // 2
    return dict(
        n=n, m=m, p=p,
        F=mom["F"], k4_ratio=mom["k4_ratio"],
        p_collide=p_collide, p_unif=p_unif,
        coll2_rec=coll2_rec,
        coll2_exact=(mom["sumG2"] - C) / (C * C),
        eta_0=eta.get(0, float("nan")),
        eta_mid=eta.get(mid, float("nan")),
        eta_m1=eta.get(m - 1, float("nan")),
        wex=wex,
        eta=eta,
        excess_l2=math.sqrt(sum(v * v for v in excess.values() if True) / len(excess)),
        **{f"four_{k}": v for k, v in four.items()},
    )


def main() -> None:
    keys = [
        (16, 8, 17, "tiny"),
        (18, 6, 19, "hiκ"),
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (22, 11, 89, "hiC"),
    ]
    print("=== η_k collision kernels (U-stat order-2) ===")
    print(
        f"{'cell':16} {'tag':5} {'κ4':>5} {'F':>5} {'wex·p²':>8} "
        f"{'η0·p²':>7} {'ηmid·p²':>8} {'4/ind':>6}"
    )
    rows = []
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        # fewer I samples for large p
        n_I = 24 if p >= 73 else 64
        four_trials = 8000 if p >= 73 else 20000
        r = cell_ustat(p, n, m, n_I=n_I, four_trials=four_trials)
        r["tag"] = tag
        rows.append(r)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['k4_ratio']:5.2f}", f"{r['F']:5.2f}",
            f"{r['wex']*(p*p):8.3f}",
            f"{r['eta_0']*(p*p):7.3f}",
            f"{r['eta_mid']*(p*p):8.3f}",
            f"{r['four_ratio_ind']:6.2f}",
        )

    print("\n=== η_k · p² profiles (1 = uniform) ===")
    for r in rows:
        eta = r["eta"]
        p2 = r["p"] * r["p"]
        ks = sorted(eta)
        prof = " ".join(f"{k}:{eta[k]*p2:.2f}" for k in ks)
        print(f"  {r['tag']:5} ({r['n']},{r['m']},{r['p']}) {prof}")

    print("\n=== reconstruct coll2 vs exact ===")
    for r in rows:
        print(
            f"  {r['tag']:5} rec={r['coll2_rec']:.6e} "
            f"exact={r['coll2_exact']:.6e} "
            f"rel={abs(r['coll2_rec']-r['coll2_exact'])/max(r['coll2_exact'],1e-30):.2e}"
        )

    soft = next(r for r in rows if r["tag"] == "SOFT")
    liq = next(r for r in rows if r["tag"] == "liq")
    print("\n=== SOFT vs liquid η excess ===")
    p2 = soft["p"] ** 2
    for k in range(soft["m"]):
        ds = soft["eta"][k] * p2
        dl = liq["eta"][k] * p2
        print(f"  k={k}: Soft ηp²={ds:.3f} liq={dl:.3f} Δ={ds-dl:+.3f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
