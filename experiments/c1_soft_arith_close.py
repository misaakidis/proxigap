#!/usr/bin/env python3
r"""Close Soft as arithmetic Exc: exhaustive cool_k on prize (n,p) + lift check.

1. All even n∈[12,32], p with n|(p−1), for which some m has dens≥6 and
   ops=n m p²≤2e8: compute cool_k = min{k≥3: W(k)≤2.2}.
2. List (n,p) with cool_k≥7 or ≥8 — Soft uniqueness of (24,73).
3. Lift: on mid dens≥6 F∈[0.15,0.9), does W≤2.2 ⇒ E₄¹≤3 ⇒ κ₄≤3?
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, mu_n, p_max_for_dens, primes_upto
from c1_gauss_e4_pi1 import E4_pi1_power, pi1_field
from c1_newton_phase_quad import cell_newton_phase


def cool_k_of(p: int, n: int, kmax: int = 14) -> tuple[int, dict[int, float]]:
    p1 = pi1_field(p, n)
    curve = {}
    cool = None
    for k in range(3, min(n, kmax) + 1):
        w = E4_pi1_power(p1, k)["E4"]
        curve[k] = w
        if cool is None and w <= 2.2:
            cool = k
    return (cool if cool is not None else kmax + 1), curve


def eligible_np(ops_max: float = 2e8, dens_min: float = 6.0):
    """Yield (n,p, ms) where ms = list of m with dens≥6 and ops ok."""
    out = []
    for n in range(12, 33, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C < 100:
                continue
            for p in primes_upto(p_max_for_dens(C, dens_min)):
                if p <= n or (p - 1) % n:
                    continue
                dens = (C / (p * p)) / (2 * math.log(p))
                if dens < dens_min - 0.5:
                    continue
                ops = n * m * p * p
                if ops > ops_max:
                    continue
                out.append((n, m, p, dens))
    # group by (n,p)
    from collections import defaultdict
    g = defaultdict(list)
    for n, m, p, dens in out:
        g[(n, p)].append((m, dens))
    return g


def main() -> None:
    g = eligible_np()
    print(f"=== cool_k census: {len(g)} prize (n,p) pairs ===")
    hot7 = []
    hot8 = []
    rows = []
    for (n, p), ms in sorted(g.items()):
        ck, curve = cool_k_of(p, n)
        m_list = sorted(m for m, _ in ms)
        dens_at = {m: d for m, d in ms}
        # dens≥6 m strictly below cool_k
        below = [m for m in m_list if m < ck and dens_at[m] >= 6.0 - 1e-9]
        # refine dens with exact gate used elsewhere: lam/(2log p) needs G —
        # here use combinatorial dens
        below = [m for m in m_list if m < ck]
        rows.append(dict(n=n, p=p, cool_k=ck, ms=m_list, below=below, index=(p - 1) // n))
        if ck >= 7:
            hot7.append((n, p, ck, below, (p - 1) // n))
        if ck >= 8:
            hot8.append((n, p, ck, below, (p - 1) // n))

    print(f"(n,p) with cool_k≥7: {len(hot7)}")
    for n, p, ck, below, idx in sorted(hot7, key=lambda z: -z[2]):
        print(f"  ({n},{p}) cool_k={ck} idx={idx} m_eligible={g[(n,p)]} below_cool={below}")
    print(f"(n,p) with cool_k≥8: {len(hot8)}")
    for n, p, ck, below, idx in hot8:
        print(f"  ({n},{p}) cool_k={ck} idx={idx} below_cool={below}")

    # Soft classification: dens≥6 combinatorial + m < cool_k
    soft_cand = []
    for r in rows:
        n, p, ck = r["n"], r["p"], r["cool_k"]
        for m, dens in g[(n, p)]:
            if dens >= 6.0 - 0.5 and m < ck:
                soft_cand.append((n, m, p, dens, ck, r["index"]))
    print(f"\nCells with dens≳6 and m < cool_k: {len(soft_cand)}")
    for t in soft_cand:
        print(f"  {t}")

    print("\n=== Lift check: W≤2.2 ⇒ E₄¹≤3 ⇒ κ₄≤3 on mid band? ===")
    from c1_dp_quotient_census import candidate_cells

    holes_w_e41 = []
    holes_e41_k4 = []
    holes_w_k4 = []
    n_mid = 0
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        x = np.delete(G.ravel(), 0)
        F = float(x.var()) / lam
        if not (0.15 <= F < 0.9):
            continue
        n_mid += 1
        p1 = pi1_field(p, n)
        W = E4_pi1_power(p1, m)["E4"]
        r = cell_newton_phase(p, n, m)
        E41 = r["E4hat"]  # wait — E4hat is E4 of |B|e^{iθ}; need E41 full
        # cell_newton_phase returns E4M and E4hat; E41 in pi2 sense is E4hat
        # Actually E4¹ = E4(|B| exp(i m arg π1)) = E4hat in newton_phase_quad
        E41 = r["E4hat"]
        k4 = r["k4_ratio"]
        if W <= 2.2 and E41 > 3:
            holes_w_e41.append((n, m, p, W, E41, k4))
        if E41 <= 3 and k4 > 3:
            holes_e41_k4.append((n, m, p, W, E41, k4))
        if W <= 2.2 and k4 > 3:
            holes_w_k4.append((n, m, p, W, E41, k4))

    print(f"mid cells checked: {n_mid}")
    print(f"holes W≤2.2 but E₄¹>3: {holes_w_e41}")
    print(f"holes E₄¹≤3 but κ₄>3: {holes_e41_k4}")
    print(f"holes W≤2.2 but κ₄>3: {holes_w_k4}")

    # Soft values
    print("\nSoft layer values:")
    p1 = pi1_field(73, 24)
    print(f"  W(7)={E4_pi1_power(p1,7)['E4']:.3f}")
    r = cell_newton_phase(73, 24, 7)
    print(f"  E4hat(E₄¹)={r['E4hat']:.3f} E4M={r['E4M']:.3f} κ4={r['k4_ratio']:.3f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
