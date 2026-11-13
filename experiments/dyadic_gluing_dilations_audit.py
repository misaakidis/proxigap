#!/usr/bin/env python3
"""Audit for section 11 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Middle coefficient of complete sections at N = 32, over ALL 16 odd
dilations (section 10 of the note used the identity embedding only).

Setting.  T a complete section (16 points, one of each antipodal pair),
G(phi) = prod sin((phi - theta_t)/2), K = 8, sigma = sign of the mean of G.
A certificate is a measure mu >= 0 on {sigma G > 0}, of total mass 1, with
vanishing moments of orders 1..8.  Grid: 2048 points upstairs (1024
downstairs under phi -> 2 phi), moments matched by linear programming
(HiGHS).  A feasible point is a certificate up to solver tolerance; an
infeasible grid is not a proof that none exists.

Six sections are drawn with seed 7 (sixteen fair coins, rejecting sets
inside an open half circle); 96 pairs (section, dilation) in all.

Claims asserted:

  1. A certificate exists at 32 of the 96 pairs, and at 2 to 10 of the 16
     dilations of each section.
  2. With only the even moments imposed, or only the odd moments, the
     program is feasible at all 96 pairs.  Neither half is the obstruction.
  3. Symmetric lift (note 10.2): a measure downstairs on the free set,
     exact to degree 4, exists at 6 of the 96 pairs.
  4. Decoupled gluing fails.  Choose nu downstairs on the allowed set, exact
     to degree 4, without reference to the odd moments, in two ways (the
     measure of smallest maximal weight; the average of 30 random vertices,
     numpy seed 1).  Then ask for a division s of its mass between the two
     sheets, |s| <= 1, forced where one sheet is forbidden, with vanishing
     odd moments up to 8.  No such division exists at any of the 96 pairs,
     for either choice, including the 32 pairs that have a certificate.
  5. The mass on the forced region is between 0.16 and 0.62 for the
     certificates found in 1 and at least 0.45 for the decoupled measures.

Runtime: under a minute.  Requires numpy and scipy.
"""
import math
import random
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import binary_carry_coincidence_audit as base  # noqa: E402

H = 1024
GRID = 2 * H
PHI = (np.arange(GRID) + 0.5) * 2 * math.pi / GRID   # PHI[i+H] = PHI[i] + pi
N, K = 32, 8


def rows(p, top, parity=None):
    ks = [k for k in range(1, top + 1) if parity is None or k % 2 == parity]
    return np.vstack([np.cos(k * p) for k in ks] + [np.sin(k * p) for k in ks])


def solve(cost, A, lo=0, hi=None):
    b = np.zeros(A.shape[0])
    b[0] = 1
    r = linprog(cost, A_eq=A, b_eq=b, bounds=(lo, hi), method="highs")
    return r.x if r.status == 0 else None


def upstairs(G, sg, parity=None, cost=True):
    idx = np.where(sg * G > 0)[0]
    A = np.vstack([np.ones(len(idx)), rows(PHI[idx], K, parity)])
    x = solve(-sg * G[idx] if cost else np.zeros(len(idx)), A)
    if x is None:
        return None
    mu = np.zeros(GRID)
    mu[idx] = x
    return mu


def downstairs(G, sg, rng, kind):
    a, b = sg * G[:H] > 0, sg * G[H:] > 0
    ok = (a & b) if kind == "free" else (a | b)
    idx = np.where(ok)[0]
    A = np.vstack([np.ones(len(idx)), rows(2 * PHI[idx], K // 2)])
    nu = np.zeros(H)
    if kind == "free":
        x = solve(np.zeros(len(idx)), A)
        if x is None:
            return None
        nu[idx] = x
    elif kind == "spread":
        n = len(idx)
        cost = np.zeros(n + 1)
        cost[-1] = 1
        b_eq = np.zeros(A.shape[0])
        b_eq[0] = 1
        r = linprog(cost, A_ub=np.hstack([np.eye(n), -np.ones((n, 1))]),
                    b_ub=np.zeros(n),
                    A_eq=np.hstack([A, np.zeros((A.shape[0], 1))]), b_eq=b_eq,
                    bounds=(0, None), method="highs")
        if r.status != 0:
            return None
        nu[idx] = r.x[:n]
    else:
        got = 0
        for _ in range(30):
            x = solve(rng.standard_normal(len(idx)), A)
            if x is not None:
                nu[idx] += x
                got += 1
        if not got:
            return None
        nu /= got
    return nu


def division_exists(G, sg, nu):
    idx = np.where(nu > 1e-12)[0]
    bounds = []
    for i in idx:
        a, b = sg * G[i] > 0, sg * G[i + H] > 0
        if a and b:
            bounds.append((-nu[i], nu[i]))
        elif a:
            bounds.append((nu[i], nu[i]))
        else:
            bounds.append((-nu[i], -nu[i]))
    A = rows(PHI[idx], K, 1)
    r = linprog(np.zeros(len(idx)), A_eq=A, b_eq=np.zeros(A.shape[0]),
                bounds=bounds, method="highs")
    return r.status == 0


def forced_mass(G, sg, nu):
    return float(nu[(sg * G[:H] > 0) != (sg * G[H:] > 0)].sum())


def main():
    rng = random.Random(7)
    nrng = np.random.default_rng(1)
    count = dict(joint=0, even=0, odd=0, sym=0, spread=0, avg=0)
    per_section, f_joint, f_dec = [], [], []
    done = 0
    while done < 6:
        T = sorted(c + (16 if rng.random() < 0.5 else 0) for c in range(16))
        if base.in_semicircle(N, T):
            continue
        done += 1
        good = 0
        for a in range(1, N, 2):
            theta = np.array(sorted((a * t) % N for t in T)) * 2 * math.pi / N
            G = np.prod(np.sin((PHI[:, None] - theta[None, :]) / 2), axis=1)
            sg = 1 if G.mean() > 0 else -1
            mu = upstairs(G, sg)
            if mu is not None:
                good += 1
                nu = mu[:H] + mu[H:]
                psi = 2 * PHI[:H]
                assert all(abs((nu * np.exp(1j * k * psi)).sum()) < 1e-7
                           for k in range(1, 5))          # lifting lemma
                f_joint.append(forced_mass(G, sg, nu))
            count["even"] += upstairs(G, sg, 0, cost=False) is not None
            count["odd"] += upstairs(G, sg, 1, cost=False) is not None
            count["sym"] += downstairs(G, sg, nrng, "free") is not None
            for kind in ("spread", "avg"):
                nu = downstairs(G, sg, nrng, kind)
                assert nu is not None
                f_dec.append(forced_mass(G, sg, nu))
                count[kind] += division_exists(G, sg, nu)
        count["joint"] += good
        per_section.append(good)
        print(T, "certified dilations:", good, flush=True)
    print(count)
    print("certified dilations per section:", per_section)
    print("forced mass, certificates: min %.3f mean %.3f max %.3f"
          % (min(f_joint), sum(f_joint) / len(f_joint), max(f_joint)))
    print("forced mass, decoupled measures: min %.3f mean %.3f"
          % (min(f_dec), sum(f_dec) / len(f_dec)))
    assert count["joint"] == 32 and sorted(per_section) == [2, 4, 4, 4, 8, 10]
    assert count["even"] == 96 and count["odd"] == 96
    assert count["spread"] == 0 and count["avg"] == 0
    assert count["sym"] == 6
    assert 0.16 < min(f_joint) and max(f_joint) < 0.62 and min(f_dec) > 0.45
    return count


if __name__ == "__main__":
    main()
    print("PASS")
