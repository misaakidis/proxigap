#!/usr/bin/env python3
r"""ROUND 7 VERIFICATION: the coset charge and the descended calculus.

Tested at q=97, n=32, k=2, t=24 (agreement demand k+s = 8), level H=8
(mu_8 cosets, M = 4, indexed by w = x^8 in mu_4):

  E1  general lines: slopes with a full-coset agreement number <= 1 per
      non-locally-descended coset (the general-line clause of P-G2).
  E2  mono32 = (x^17, x^8) as a descended line: the crossing+fusion
      calculus predicts the bad-slope set EXACTLY (== ground truth by
      exhaustive agreement analysis).  Also: B > t+1.
  E3  random descended lines at H=8: prediction == ground truth, 3/3;
      B >> t+1 (the adversarial answer to Round-6 target (i)).
  E4  the near-miss lemma: the constant-crossing design (Moebius map
      constant in gamma) extends agreement but stays MUTUAL -- the
      hinge of P-G2's proof.
  E5  the triple charge (k=2 form): every bad slope of every tested
      line is the unique solution of a non-identical (pair, y)
      equation -- the mechanism that generalizes to the coset charge
      at coset sizes >= k.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_round6_20260814 import Q, mk_domain

T0 = time.time()
N, K, T = 32, 2, 24
M_AGREE = N - T                       # k+s = 8
H = 8                                 # level: mu_8 cosets, M = 4
DOM = mk_domain(Q, N)
WVAL = [int(pow(int(x), H, Q)) for x in DOM]
WS = sorted(set(WVAL))                # mu_4 values
COSET = {w: [i for i in range(N) if WVAL[i] == w] for w in WS}

c = np.arange(Q)
CW = ((c[:, None, None] + c[None, :, None] * DOM[None, None, :]) % Q
      ).reshape(Q * Q, N)


def interp2(f, i1, i2):
    x1, x2 = int(DOM[i1]), int(DOM[i2])
    c1 = (int(f[i1]) - int(f[i2])) * pow((x1 - x2) % Q, Q - 2, Q) % Q
    c0 = (int(f[i1]) - c1 * x1) % Q
    return c0, c1


def explained(f, S):
    c0, c1 = interp2(f, S[0], S[1])
    return all((c0 + c1 * int(DOM[i])) % Q == int(f[i]) for i in S)


def find_bad_witness(f1, f2, gam):
    g = (f1 + gam * f2) % Q
    A = (CW == g[None, :]).sum(1)
    for ci in np.where(A >= M_AGREE)[0]:
        Ag = np.where(CW[ci] == g)[0].tolist()
        cnt = 0
        for S in combinations(Ag, M_AGREE):
            cnt += 1
            if cnt > 30000:
                break
            S = list(S)
            if not (explained(f1, S) and explained(f2, S)):
                return S, int(ci)
    return None


def ground_bad(f1, f2):
    return {g for g in range(Q) if find_bad_witness(f1, f2, g)}


def desc_f(P, Qd):
    return np.array([(P[WVAL[i]] + int(DOM[i]) * Qd[WVAL[i]]) % Q
                     for i in range(N)], dtype=np.int64)


def solve_aff(a, b):
    # solutions of a + gamma*b = 0: 'all' | None | unique gamma
    if a == 0 and b == 0:
        return 'all'
    if b == 0:
        return None
    return (-a) * pow(b, Q - 2, Q) % Q


def predict_bad(P1, Q1, P2, Q2):
    pred = set()
    for w0 in WS:                                 # crossing charges
        for i in range(N):
            w, x = WVAL[i], int(DOM[i])
            if w == w0:
                continue
            a = (P1[w] + x * Q1[w] - P1[w0] - x * Q1[w0]) % Q
            b = (P2[w] + x * Q2[w] - P2[w0] - x * Q2[w0]) % Q
            s = solve_aff(a, b)
            if s not in ('all', None):
                pred.add(s)
    for w0, w in combinations(WS, 2):             # fusion charges
        sP = solve_aff((P1[w] - P1[w0]) % Q, (P2[w] - P2[w0]) % Q)
        sQ = solve_aff((Q1[w] - Q1[w0]) % Q, (Q2[w] - Q2[w0]) % Q)
        if sP == 'all' and sQ == 'all':
            continue                              # identical cosets: mutual
        if sP == 'all':
            sol = sQ
        elif sQ == 'all':
            sol = sP
        elif sP is not None and sP == sQ:
            sol = sP
        else:
            sol = None
        if sol is None:
            continue
        d1 = (P1[w], Q1[w]) != (P1[w0], Q1[w0])
        d2 = (P2[w], Q2[w]) != (P2[w0], Q2[w0])
        if d1 or d2:                              # non-mutual fusion
            pred.add(sol)
    return pred


def main():
    rng = np.random.default_rng(7)
    print(f"q={Q} n={N} k={K} t={T}  k+s={M_AGREE}  level h={H}"
          f"  M={len(WS)} cosets  t+1={T + 1}\n")

    # ---- E1: general lines, full-coset agreements --------------------
    f1 = rng.integers(0, Q, N)
    f2 = rng.integers(0, Q, N)
    cnt = sum(1 for g in range(Q)
              if any(explained((f1 + g * f2) % Q, COSET[w]) for w in WS))
    bg = len(ground_bad(f1, f2))
    print(f"E1  random line: slopes with a full-coset agreement: {cnt}"
          f"  (<= M per level);  B_ground = {bg}")
    f1a = f1.copy()                                # one coset made affine
    for i in COSET[WS[0]]:
        f1a[i] = (5 + 9 * int(DOM[i])) % Q
    cnt = sum(1 for g in range(Q)
              if any(explained((f1a + g * f2) % Q, COSET[w]) for w in WS))
    print(f"    one-coset-affine f1: slopes with full-coset agreement:"
          f" {cnt}  (the <=1-per-coset clause)")

    # ---- E2: mono32 exact prediction ---------------------------------
    P1 = {w: 0 for w in WS}
    Q1d = {w: w * w % Q for w in WS}
    P2 = {w: w for w in WS}
    Q2d = {w: 0 for w in WS}
    f1, f2 = desc_f(P1, Q1d), desc_f(P2, Q2d)
    assert all(int(f1[i]) == pow(int(DOM[i]), 17, Q) for i in range(N))
    assert all(int(f2[i]) == pow(int(DOM[i]), 8, Q) for i in range(N))
    pred = predict_bad(P1, Q1d, P2, Q2d)
    ground = ground_bad(f1, f2)
    print(f"\nE2  mono32 (x^17,x^8): |pred|={len(pred)}"
          f" |ground|={len(ground)}  pred==ground: {pred == ground};"
          f"  B={len(ground)} vs t+1={T + 1}")

    # ---- E3: random descended lines ----------------------------------
    print("\nE3  random descended lines at h=8:")
    first_desc = None
    for trial in range(3):
        P1 = {w: int(rng.integers(0, Q)) for w in WS}
        Q1d = {w: int(rng.integers(0, Q)) for w in WS}
        P2 = {w: int(rng.integers(0, Q)) for w in WS}
        Q2d = {w: int(rng.integers(0, Q)) for w in WS}
        f1, f2 = desc_f(P1, Q1d), desc_f(P2, Q2d)
        pred = predict_bad(P1, Q1d, P2, Q2d)
        ground = ground_bad(f1, f2)
        if first_desc is None:
            first_desc = (f1, f2, ground)
        print(f"    trial {trial}: |pred|={len(pred)}"
              f" |ground|={len(ground)}  equal: {pred == ground};"
              f"  B={len(ground)} vs t+1={T + 1}")

    # ---- E4: the near-miss (constant crossing => mutual) -------------
    w0, w1 = WS[0], WS[1]
    x1i = COSET[w1][3]
    x1 = int(DOM[x1i])
    P1 = {w: int(rng.integers(0, Q)) for w in WS}
    Q1d = {w: int(rng.integers(0, Q)) for w in WS}
    P2 = {w: int(rng.integers(0, Q)) for w in WS}
    Q2d = {w: int(rng.integers(0, Q)) for w in WS}
    P1[w1] = (P1[w0] - x1 * (Q1d[w1] - Q1d[w0])) % Q
    P2[w1] = (P2[w0] - x1 * (Q2d[w1] - Q2d[w0])) % Q
    f1, f2 = desc_f(P1, Q1d), desc_f(P2, Q2d)
    ok4 = True
    for gam in rng.integers(0, Q, 5):
        gam = int(gam)
        g = (f1 + gam * f2) % Q
        c0 = (P1[w0] + gam * P2[w0]) % Q
        c1 = (Q1d[w0] + gam * Q2d[w0]) % Q
        S = COSET[w0] + [x1i]
        agree = all((c0 + c1 * int(DOM[i])) % Q == int(g[i]) for i in S)
        mut = explained(f1, S) and explained(f2, S)
        ok4 = ok4 and agree and mut
    print(f"\nE4  constant-crossing design: agreement extends to 9 pts"
          f" at every slope but stays MUTUAL: {ok4}")

    # ---- E5: the triple charge ---------------------------------------
    def charge(f1, f2, gam):
        S, _ = find_bad_witness(f1, f2, gam)
        i1, i2 = S[0], S[1]
        I1 = interp2(f1, i1, i2)
        I2 = interp2(f2, i1, i2)
        for y in S[2:]:
            xy = int(DOM[y])
            a = (int(f1[y]) - (I1[0] + I1[1] * xy)) % Q
            b = (int(f2[y]) - (I2[0] + I2[1] * xy)) % Q
            if (a, b) == (0, 0):
                continue
            assert b != 0, "y in agreement forces b!=0 when a!=0"
            return (-a) * pow(b, Q - 2, Q) % Q == gam
        return False                               # would mean S explained

    mono_bad = ground_bad(desc_f({w: 0 for w in WS},
                                 {w: w * w % Q for w in WS}),
                          desc_f({w: w for w in WS},
                                 {w: 0 for w in WS}))
    f1m = desc_f({w: 0 for w in WS}, {w: w * w % Q for w in WS})
    f2m = desc_f({w: w for w in WS}, {w: 0 for w in WS})
    okm = all(charge(f1m, f2m, g) for g in mono_bad)
    fd1, fd2, gset = first_desc
    okd = all(charge(fd1, fd2, g) for g in gset)
    print(f"\nE5  triple charge recovers gamma from (pair,y) equation:"
          f"  mono32 {len(mono_bad)}/{len(mono_bad)}: {okm};"
          f"  descended {len(gset)}/{len(gset)}: {okd}")

    # ---- prize-scale arithmetic for the note -------------------------
    print("\nprize-scale coset ladder (k = rho*n, n = 2^20, s* banked):")
    for rho_inv, sstar in ((2, 4113), (4, 3358), (8, 2261), (16, 1409)):
        n = 1 << 20
        k = n // rho_inv
        need = k + sstar
        levels = [1 << j for j in range(1, 21) if (1 << j) < n]
        ok_lv = [h for h in levels if h >= k and h >= need]
        hmin = min(ok_lv) if ok_lv else None
        chg = sum((n // h) * (n + n // h) for h in levels if h >= k)
        print(f"  rate 1/{rho_inv:<2d} k+s*={need:>7d}  min all-close"
              f" level h={hmin}  coset-charge bound 2^{np.log2(chg):.1f}")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
