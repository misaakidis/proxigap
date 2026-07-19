#!/usr/bin/env python3
"""Verify the M1 gas-half theorem and the near-even transfer lemma
(notes/m1_gas_half_theorem.md).

Config: q = 97, mu_16 -> mu_8, level-down code RS[F_97, mu_8, 3], thresholds
t in {4,5,6}. Exact cluster enumeration: for each gamma in F_q, every codeword
with agr >= 3 arises by interpolating some 3-subset of positions.

PREDICTIONS (registered before first run):
  M1a: for every word tested (random / gas / near-even / subgroup-error /
       coset-fiber) and every t in {4,5,6}:
       #bad(gamma) <= sum_{c in clusters} n_live/(t - |Z_c|)  (exact ints).
  M1b: for random words at t=4 the bound overestimates by O(1) factor
       (median ratio bound/actual in [1, 30]), not by a power of q.
  M1c: for near-even words (n_live = w <= 2) and f delta-far:
       dist(fold_gamma f, C') >= (delta - 4w/16)*8 for ALL gamma, where
       delta = dist(f, RS[mu_16, 5])/16 (k = 2k'-1 = 5).
  M1d: subgroup-error words (error supported on mu_8 image positions) have
       some cluster c with |Z_c| >= 2 AND n_live >= 4 (the sandwich),
       while random words have max |Z_c| <= 1 typically.
"""

import itertools
import random

import numpy as np

Q, N, H, KP = 97, 16, 8, 3          # field, level-n, level-n/2, down-code dim
K_UP = 2 * KP - 1                    # level-n code dimension for transfer test
rng = random.Random(71)


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


G = primitive_root(Q)
ZETA = pow(G, (Q - 1) // N, Q)
X = [pow(ZETA, i, Q) for i in range(N)]           # mu_16; X[i+8] = -X[i]
Y = [pow(ZETA, 2 * i, Q) for i in range(H)]       # mu_8 = squares
INV2 = pow(2, -1, Q)
INVX = [pow(x, -1, Q) for x in X]

# interpolation tensor for the down code: 3-subsets of mu_8
SUBS = list(itertools.combinations(range(H), KP))
E = np.zeros((len(SUBS), H, KP), dtype=np.int64)
for s_i, T in enumerate(SUBS):
    for j, tj in enumerate(T):
        den = 1
        for l in T:
            if l != tj:
                den = den * (Y[tj] - Y[l]) % Q
        den = pow(den, -1, Q)
        for m in range(H):
            num = 1
            for l in T:
                if l != tj:
                    num = num * (Y[m] - Y[l]) % Q
            E[s_i, m, j] = num * den % Q
IDX = np.array(SUBS)

# interpolation for the UP code (k=5) distance, used in the transfer test
SUBS5 = list(itertools.combinations(range(N), K_UP))
E5 = np.zeros((len(SUBS5), N, K_UP), dtype=np.int64)
for s_i, T in enumerate(SUBS5):
    for j, tj in enumerate(T):
        den = 1
        for l in T:
            if l != tj:
                den = den * (X[tj] - X[l]) % Q
        den = pow(den, -1, Q)
        for m in range(N):
            num = 1
            for l in T:
                if l != tj:
                    num = num * (X[m] - X[l]) % Q
            E5[s_i, m, j] = num * den % Q
IDX5 = np.array(SUBS5)


def dist_up(f):
    fv = np.asarray(f, dtype=np.int64)
    evals = np.einsum("smk,sk->sm", E5, fv[IDX5]) % Q
    return N - (evals == fv).sum(axis=1).max()


def split(f):
    fe = [(f[i] + f[i + H]) * INV2 % Q for i in range(H)]
    fo = [(f[i] - f[i + H]) * INV2 * INVX[i] % Q for i in range(H)]
    return fe, fo


def clusters_and_bad(fe, fo, t):
    """Exact: for each gamma, codewords with agr >= t; returns
    (bad_count, {c: (|Z_c|, set of bad gammas)})."""
    info = {}
    bad = set()
    for g in range(Q):
        w = [(fe[i] + g * fo[i]) % Q for i in range(H)]
        fv = np.asarray(w, dtype=np.int64)
        evals = np.einsum("smk,sk->sm", E, fv[IDX]) % Q
        agr = (evals == fv).sum(axis=1)
        hit = False
        for s_i in np.nonzero(agr >= t)[0]:
            c = tuple(evals[s_i])
            hit = True
            if c not in info:
                zc = sum(1 for i in range(H) if fo[i] == 0 and fe[i] == c[i])
                info[c] = [zc, set()]
            info[c][1].add(g)
        if hit:
            bad.add(g)
    return len(bad), info


def check_M1a(f, t):
    fe, fo = split(f)
    nlive = sum(1 for v in fo if v != 0)
    nbad, info = clusters_and_bad(fe, fo, t)
    if any(zc >= t for zc, _ in info.values()):
        return None  # hypothesis |Z_c| < t violated (sandwich word) — skip
    bound = sum(nlive / (t - zc) for zc, _ in info.values())
    return nbad, bound, nlive, info


def rand_line_up():
    cs = [rng.randrange(Q) for _ in range(K_UP)]
    return [sum(c * pow(x, i, Q) for i, c in enumerate(cs)) % Q for x in X]


families = {
    "random": lambda: [rng.randrange(Q) for _ in range(N)],
    "gas wt10": lambda: [
        (v + (rng.randrange(1, Q) if i in set(rng.sample(range(N), 10)) else 0))
        % Q for i, v in enumerate(rand_line_up())],
    "near-even w<=2": lambda: (lambda base: [
        (base[i % H] + (rng.randrange(1, Q) if i in set(rng.sample(range(N), 2))
                        else 0)) % Q
        for i in range(N)])([rng.randrange(Q) for _ in range(H)]),
    "subgroup-err": lambda: [
        (v + (rng.randrange(1, Q) if i % 2 == 0 else 0)) % Q
        for i, v in enumerate(rand_line_up())],
}


def main():
    print(f"RS[F_{Q}], mu_{N} -> mu_{H}, k'={KP}, k={K_UP}")
    # M1a / M1b
    for t in (4, 5, 6):
        ratios, viol, skipped = [], 0, 0
        for name, gen in families.items():
            for _ in range(60):
                r = check_M1a(gen(), t)
                if r is None:
                    skipped += 1
                    continue
                nbad, bound, _, _ = r
                if nbad > bound + 1e-9:
                    viol += 1
                if nbad > 0:
                    ratios.append(bound / nbad)
        med = np.median(ratios) if ratios else float("nan")
        print(f"M1a t={t}: violations={viol}/240 (skipped {skipped} sandwich)"
              f"  M1b median bound/actual = {med:.1f}")

    # M1c: transfer lemma
    worst = None
    for _ in range(200):
        f = families["near-even w<=2"]()
        fe, fo = split(f)
        w = sum(1 for v in fo if v != 0)
        d_up = dist_up(f) / N
        for g in rng.sample(range(Q), 20):
            wd = [(fe[i] + g * fo[i]) % Q for i in range(H)]
            fv = np.asarray(wd, dtype=np.int64)
            evals = np.einsum("smk,sk->sm", E, fv[IDX]) % Q
            d_dn = (H - (evals == fv).sum(axis=1).max()) / H
            slack = d_dn - (d_up - 4 * w / N)
            if worst is None or slack < worst:
                worst = slack
    print(f"M1c transfer: min slack dist_down - (delta - 4w/n) = {worst:.4f} "
          f"(PASS iff >= 0)")

    # M1d': engineered sandwich word — f_o dead on D (|D|=4) where f_e matches
    # a down-codeword, live elsewhere. Predict: sandwich hit rate ~100%.
    def engineered():
        cs = [rng.randrange(Q) for _ in range(KP)]
        c = [sum(a * pow(y, i, Q) for i, a in enumerate(cs)) % Q for y in Y]
        D = set(rng.sample(range(H), 4))
        fe = [c[i] if i in D else rng.randrange(Q) for i in range(H)]
        fo = [0 if i in D else rng.randrange(1, Q) for i in range(H)]
        return [(fe[i % H] + X[i] * fo[i % H]) % Q for i in range(N)]

    hits = 0
    for _ in range(50):
        f = engineered()
        fe, fo = split(f)
        nlive = sum(1 for v in fo if v != 0)
        _, info = clusters_and_bad(fe, fo, 4)
        zmax = max((zc for zc, _ in info.values()), default=0)
        if zmax >= 2 and nlive >= 4:
            hits += 1
    print(f"M1d' engineered: sandwich hit rate {hits}/50")

    # M1d: sandwich occupancy
    for name in ("random", "subgroup-err"):
        hits = 0
        for _ in range(100):
            f = families[name]()
            fe, fo = split(f)
            nlive = sum(1 for v in fo if v != 0)
            _, info = clusters_and_bad(fe, fo, 4)
            zmax = max((zc for zc, _ in info.values()), default=0)
            if zmax >= 2 and nlive >= 4:
                hits += 1
        print(f"M1d {name}: sandwich words (max Z_c >= 2 and n_live >= 4): "
              f"{hits}/100")


if __name__ == "__main__":
    main()
