#!/usr/bin/env python3
"""Quenched vs annealed for RS covering, one grid step inside the covering radius.

The prize question (62-grid-point window): is Pr[random word has a codeword at
agreement >= k+a] ~ min(1, E) (concentration) or << E (condensation)?

Scaled to exactness: RS[F_p, D, k], n = 16, k = 8, agreement 8+a for a = 1,2.
For each random word, enumerate ALL C(16,8) = 12870 interpolating codewords and
measure the max extra agreement exactly. Sweep p so E_1 = ~C(16,9)/p crosses 1.

Controls:
  - D = mu_16 (smooth, the crystal)  vs  D = random 16-subset of F_p^*.
  - mean X_1 must equal the annealed E_1 EXACTLY (an identity) -- calibration.
  - Pr[X_1 > 0] vs the Poisson null 1 - exp(-E_>=1): the actual measurement.
"""
import itertools, random, sys
import numpy as np

n, k = 16, 8
SUBSETS = np.array(list(itertools.combinations(range(n), k)), dtype=np.int64)
NS = len(SUBSETS)                                   # 12870
COMP = np.array([sorted(set(range(n)) - set(s)) for s in SUBSETS], dtype=np.int64)


def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, s = x-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        v = pow(a, d, x)
        if v in (1, x-1): continue
        for _ in range(s-1):
            v = v*v % x
            if v == x-1: break
        else: return False
    return True


def prime_near(target):
    x = target - (target % 16) + 1
    while not is_prime(x): x += 16
    return x


def domain(p, smooth, rng):
    if smooth:
        # mu_16: g = generator of the order-16 subgroup
        while True:
            a = rng.randrange(2, p)
            g = pow(a, (p-1)//16, p)
            if pow(g, 8, p) != 1: break
        return np.array([pow(g, i, p) for i in range(16)], dtype=np.int64)
    else:
        return np.array(rng.sample(range(1, p), 16), dtype=np.int64)


def coeff_tensor(x, p):
    """C[t, j, y]: value at point index y (in COMP[t]) of the Lagrange basis of
    node j (in SUBSETS[t]).  c = N_T(x_y)/((x_y - x_j) * d_j)."""
    xs = x[SUBSETS]                                  # NS x 8 nodes
    xc = x[COMP]                                     # NS x 8 eval points
    # d_j = prod_{i != j} (x_j - x_i)  mod p
    d = np.ones((NS, k), dtype=np.int64)
    for i in range(k):
        for j in range(k):
            if i != j:
                d[:, j] = d[:, j] * ((xs[:, j] - xs[:, i]) % p) % p
    # N_T(y) = prod_i (y - x_i)
    NT = np.ones((NS, k), dtype=np.int64)
    for i in range(k):
        NT = NT * ((xc - xs[:, i:i+1]) % p) % p
    # inverses via Fermat, batched with Python pow on the flattened arrays
    dinv = np.array([pow(int(v), p-2, p) for v in d.ravel()],
                    dtype=np.int64).reshape(d.shape)
    ym_xj_inv = np.array([pow(int(v) % p, p-2, p)
                          for v in ((xc[:, :, None] - xs[:, None, :]) % p).ravel()],
                         dtype=np.int64).reshape(NS, k, k)   # [t, y, j]
    # C[t, y, j] = NT[t, y] * ym_xj_inv[t, y, j] * dinv[t, j]
    return NT[:, :, None] * ym_xj_inv % p * dinv[:, None, :] % p


def run_prime(p, smooth, words, rng, seed):
    x = domain(p, smooth, rng)
    C = coeff_tensor(x, p)                           # NS x 8(eval y) x 8(node j)
    nprng = np.random.default_rng(seed)
    hitmax = np.zeros(words, dtype=np.int64)
    X1 = np.zeros(words, dtype=np.int64)
    for wi in range(words):
        w = nprng.integers(0, p, size=n, dtype=np.int64)
        ws = w[SUBSETS]                              # NS x 8 node values
        # h_T(x_y) = sum_j C[t,y,j] * w_{T_j}
        ev = np.einsum('tyj,tj->ty', C, ws) % p      # NS x 8 evals at COMP
        extra = (ev == w[COMP]).sum(axis=1)          # NS
        M = int(extra.max())
        hitmax[wi] = M
        if M >= 1:
            # dedupe codewords with extra >= 1 for exact X_1
            q = np.nonzero(extra >= 1)[0]
            seen = set()
            for t in q:
                key = tuple(ev[t]) + tuple(SUBSETS[t]) if False else None
                # full identity: evals on COMP + the node values (= w on T)
                full = np.empty(n, dtype=np.int64)
                full[SUBSETS[t]] = ws[t]
                full[COMP[t]] = ev[t]
                seen.add(tuple(full.tolist()))
            X1[wi] = len(seen)
    return hitmax, X1


def annealed(p, a):
    """E[#codewords agreeing >= k+a with a random word], exact."""
    from math import comb
    tot = 0.0
    for m in range(k + a, n + 1):
        tot += comb(n, m) * (1.0/p)**m * (1.0 - 1.0/p)**(n - m)
    return tot * float(p)**k


def main():
    words = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    rng = random.Random(20260812)
    targets = [1430, 2860, 5720, 11440, 22880, 45760, 114400]
    print(f"n=16 k=8, {words} random words per cell; agreement k+a, a=1,2")
    print(f"{'p':>7} {'domain':>7} {'E_1':>8} {'Pr_ann':>7} {'Pr_obs':>7} "
          f"{'ratio':>6} {'mean X1':>8} {'X1/E1':>6} {'Pr2_obs':>8} {'E_2':>9}")
    for tgt in targets:
        p = prime_near(tgt)
        E1, E2 = annealed(p, 1), annealed(p, 2)
        for smooth in (True, False):
            hm, X1 = run_prime(p, smooth, words, rng, seed=hash((p, smooth)) & 0xffffffff)
            pr = float((hm >= 1).mean())
            pr2 = float((hm >= 2).mean())
            pann = 1.0 - np.exp(-E1)
            print(f"{p:>7} {'SMOOTH' if smooth else 'random':>7} {E1:8.3f} "
                  f"{pann:7.4f} {pr:7.4f} {pr/pann if pann>0 else 0:6.3f} "
                  f"{X1.mean():8.3f} {X1.mean()/E1:6.3f} {pr2:8.4f} {E2:9.5f}")


if __name__ == "__main__":
    main()
