#!/usr/bin/env python3
"""ROUND 139 (background) -- two hypothesis tests.

TEST A: THE TOWER CONJECTURE (nesting), at n = 16, k = 8.
  At rung t=3 (agreement >= k+3 = 11), does one word's list contain codewords
  from SEVERAL rungs (agreement 11, 12, 13, ...) -- i.e. do the deeper-rung
  crystal families nest inside a single list?  At the prize the nested tower
  would be 2^{126.66..126.89} against eps*|F| = 2^127: margin 0.11-0.34 bits
  instead of the single-rung 2.85.  Words tested: C.5 (x^10 - lam x^9, many
  lam), R125 (x^15 + c x^8), monomials, and hill-climbs seeded from each.
  For each: |Lambda(>= 11)| and the full agreement profile.

TEST B: CANDIDATE THEOREM 137-A AT PRIZE SCALE (Monte-Carlo saddlepoint).
  For h = 128 (the prize's dimension), m = 16..44: sample ternary weight-m
  words, compute S(r) = sum_j log|r(x_j)|^2 over the 64 embeddings, fit
  cumulants, saddlepoint-estimate  P[S >= log p^2 = 510 ln 2 / 2]  -- wait:
  need prod_j |r(x_j)|^2 >= p^2 i.e. S >= 2*255*ln2 -- and report the implied
  unconditional shell-bound  log2 N_m <= log2(shell) + log2 P[..],  against
  the shell entropy and the q^m weight.

Writes incremental JSON lines to experiments/out_round139_bg.jsonl.
"""
import sys
import json
import time
import itertools
from math import comb, log, log2, pi

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round121_listsearch_20260816 import build

OUT = open("experiments/out_round139_bg.jsonl", "a")
T0 = time.time()


def emit(obj):
    obj["t"] = round(time.time() - T0, 1)
    OUT.write(json.dumps(obj) + "\n")
    OUT.flush()


# ----------------------------------------------------------------- TEST A ---
def profile(w, subs, L, p, n, tmin):
    """agreement histogram of the distinct codewords with agreement >= tmin."""
    vals = np.einsum('sjv,sj->sv', L, w[subs]) % p
    agree = (vals == w[None, :]).sum(axis=1)
    hit = agree >= tmin
    if not hit.any():
        return {}, 0
    uni, idx = np.unique(vals[hit], axis=0, return_index=True)
    ag = agree[hit][idx]
    hist = {}
    for a in ag:
        hist[int(a)] = hist.get(int(a), 0) + 1
    return hist, len(uni)


def testA():
    n, k = 16, 8
    tmin = k + 3
    for p in (1153, 12289):
        if not (is_prime(p) and (p - 1) % n == 0):
            continue
        alpha, _ = setup(n, p)
        mu = [pow(int(alpha), i, p) for i in range(n)]
        subs, L = build(mu, k, p)
        mu_a = np.array(mu, dtype=np.int64)
        rng = np.random.default_rng(20260816)

        words = []
        # C.5:  x^10 - lam x^9  -- lam over e_1-values of antipodal-ish sets & random
        for lam in [0, 1] + [int(x) for x in rng.integers(0, p, 24)]:
            w = np.array([(pow(x, 10, p) - lam * pow(x, 9, p)) % p for x in mu],
                         dtype=np.int64)
            words.append((f"C5 lam={lam}", w))
        # e1-matched lambdas: e1 of random 10-subsets
        for _ in range(24):
            S = rng.choice(n, 10, replace=False)
            lam = int(sum(mu_a[S]) % p)
            w = np.array([(pow(x, 10, p) - lam * pow(x, 9, p)) % p for x in mu],
                         dtype=np.int64)
            words.append((f"C5 e1-matched", w))
        # R125:
        for c in [1] + [int(x) for x in mu]:
            w = np.array([(pow(x, 15, p) + c * pow(x, 8, p)) % p for x in mu],
                         dtype=np.int64)
            words.append((f"R125 c={c}", w))
        # monomials x^j, j = 8..15
        for j in range(8, 16):
            words.append((f"x^{j}", np.array([pow(x, j, p) for x in mu],
                                             dtype=np.int64)))

        best = (0, None, None)
        for name, w in words:
            hist, tot = profile(w, subs, L, p, n, tmin)
            if tot > best[0]:
                best = (tot, name, hist)
            if tot:
                emit({"test": "A", "p": p, "word": name, "list": tot,
                      "profile": hist})
        # hill climb from the best seed
        if best[1] is not None:
            _, name, _ = best
            wbest = None
            for nm, w in words:
                if nm == name:
                    wbest = w.copy()
                    break
            cur = best[0]
            for it in range(6):
                moved = False
                for tpos in rng.permutation(n):
                    old = int(wbest[tpos])
                    for v in [0, 1] + [int(x) for x in mu_a[rng.choice(n, 6, replace=False)]]:
                        wbest[tpos] = v
                        _, tot = profile(wbest, subs, L, p, n, tmin)
                        if tot > cur:
                            cur, old, moved = tot, v, True
                    wbest[tpos] = old
                if not moved:
                    break
            hist, tot = profile(wbest, subs, L, p, n, tmin)
            emit({"test": "A", "p": p, "word": f"hillclimb from {best[1]}",
                  "list": tot, "profile": hist})
        # reference: the tower prediction at n=16
        tower = {12: comb(8, 6), 14: comb(8, 7), 16: comb(8, 8)}
        emit({"test": "A", "p": p, "word": "TOWER PREDICTION (antipodal sizes)",
              "list": sum(tower.values()), "profile": tower})


# ----------------------------------------------------------------- TEST B ---
def testB():
    h = 128
    xj = np.exp(2j * pi * np.arange(1, 2 * h, 2) / (2 * h))[:64]   # 64 reps of pairs
    P2 = 2 * 255 * log(2)                       # need sum_j log|r(x_j)|^2 >= log p^2
    rng = np.random.default_rng(1)
    NS = 4000
    for m in range(16, 45, 2):
        S = np.zeros(NS)
        for s_ in range(NS):
            supp = rng.choice(h, m, replace=False)
            sgn = rng.integers(0, 2, m) * 2 - 1
            v = (sgn[None, :] * xj[:, None] ** supp[None, :]).sum(axis=1)
            a2 = np.abs(v) ** 2
            a2 = np.maximum(a2, 1e-300)
            S[s_] = np.log(a2).sum()
        mu_, sd = S.mean(), S.std()
        sk = float(((S - mu_) ** 3).mean() / sd ** 3)
        z = (P2 - mu_) / sd
        # normal + Cornish-Fisher-ish skew correction on the exponent
        from math import erfc, sqrt
        logP_norm = log2(max(0.5 * erfc(z / sqrt(2)), 1e-300)) if z < 37 else \
            log2(1 / (z * sqrt(2 * pi))) - z * z / (2 * log(2))
        shell = log2(comb(h, m)) + m
        emit({"test": "B", "m": m, "mean_S": round(mu_, 2), "sd_S": round(sd, 2),
              "skew": round(sk, 3), "z": round(z, 2),
              "log2_P_norm": round(logP_norm, 1),
              "log2_shell": round(shell, 1),
              "log2_Nm_bound": round(shell + logP_norm, 1),
              "log2_qm_weight": round(-0.98507 * m, 1)})


if __name__ == "__main__":
    emit({"start": "round139 background", "tests": ["A tower nesting", "B 137-A LD"]})
    testB()                                     # fast, do first
    testA()
    emit({"done": True})
    print("done", time.time() - T0)
