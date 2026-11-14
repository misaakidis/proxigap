"""o026yv -- N = 64, two singles: codimension-three window rigidity holds outright (round note section 238).

Setting: 30-subsets T of mu_64, T = S u {u, u+32 : u in U}, two singles S = {zeta_64^a, zeta_64^b} (pair-free,
classes avoiding U) and 14 pairs whose squares form U subset mu_32 (14 points). q_k = (-1)^k e_k(U).

Claims (asserted). Runtime: about 1 min, numpy (imports the coefficient routine of o026yt).
1. [P]+[T] Descent (dyadic note 32.1 with R_S = e_1(S) constant): e_{2k+1}(T) = e_1(S) q_k and
   e_{2k}(T) = q_k + e_2(S) q_{k-1}, e_2(S) = zeta_64^{a+b}. Checked exactly on random T.
2. [P]+[T] Odd windows factor: (e_15, e_{2m+1}, e_{29-2m}) vanish iff e_7(U) = e_m(U) = 0 at level 32, so the zeros
   are (section 236's level-32 window zeros) x 612 (pair-free S whose classes avoid U: C(18,2)*4), all structured.
   18 random (U, S) checked exactly.
3. [P]+[T] Even windows are empty: a zero of (e_15, e_{2m}, e_{30-2m}) needs e_7(U) = 0 and e_2(S) = -q_m/q_{m-1};
   since the q's lie in Q(zeta_32), e_2(S) must lie in mu_32 (one-parity S) or q_m = q_{m-1} = 0. Over all
   723 280 zeros U of e_7 (round note 220) and m = 1..7: no ratio -q_m/q_{m-1} is in mu_32 and no double gap
   occurs, so these windows have no zeros with two singles.

The prize is not proved.
"""
import random
import sys

import numpy as np

sys.path.insert(0, "experiments")
from o026yt_codim_rigidity import ROOT, coeffs_upto  # noqa: E402
from o026yu_window64_four_singles import coeffs  # noqa: E402

D16 = 16


def negarot(v, c):
    c %= 2 * D16
    sgn = 1
    if c >= D16:
        c -= D16
        sgn = -1
    out = np.roll(v, c, axis=1)
    if c:
        out[:, :c] = -out[:, :c]
    return sgn * out


def claim_descent():
    rng = random.Random(238)
    for _ in range(10):
        classes = rng.sample(range(32), 16)
        S = [c + 32 * rng.randint(0, 1) for c in classes[:2]]
        U = classes[2:]
        T = S + U + [u + 32 for u in U]
        P = coeffs(T, 32, 30)
        EU = coeffs(U, 16, 14)
        q = [[(-1) ** k * a for a in EU[k]] for k in range(15)]

        def up(v):                     # Z[zeta_32] -> Z[zeta_64]
            out = [0] * 32
            for i, a in enumerate(v):
                out[2 * i] += a
            return out

        def mul(a, b):
            out = [0] * 32
            for i, u in enumerate(a):
                if u:
                    for k, w in enumerate(b):
                        if w:
                            tt = i + k
                            if tt >= 32:
                                out[tt - 32] -= u * w
                            else:
                                out[tt] += u * w
            return out
        ES = coeffs(S, 32, 2)
        for k in range(15):
            assert P[2 * k + 1] == mul(ES[1], up(q[k]))
            even = up(q[k])
            if k >= 1:
                even = [x + y for x, y in zip(even, mul(ES[2], up(q[k - 1])))]
            assert P[2 * k] == even
    print("claim 1: descent identities exact on 10 random T")


def claim_odd_factorisation():
    masks = np.load(ROOT + "zeros_e7_n32_t14.npz")["masks"]
    E = coeffs_upto(masks[:60000], 7)
    cand = [int(m) for m, z in zip(masks[:60000], ~E[:, 3, :].any(axis=1)) if z]
    rng = random.Random(3)
    for mk in rng.sample(cand, 6):
        U = [u for u in range(32) if mk >> u & 1]
        free = [c for c in range(32) if c not in U]
        assert len(free) == 18
        for _ in range(3):
            a, b = rng.sample(free, 2)
            S = [a + 32 * rng.randint(0, 1), b + 32 * rng.randint(0, 1)]
            P = coeffs(S + U + [u + 32 for u in U], 32, 30)
            assert not any(P[15]) and not any(P[7]) and not any(P[23])
    print("claim 2: odd-window factorisation, 18/18 random (U, S) exact zeros; 612 compatible S per U")


def claim_even_empty():
    masks = np.load(ROOT + "zeros_e7_n32_t14.npz")["masks"]
    for i in range(0, len(masks), 60000):
        chunk = masks[i:i + 60000]
        E = coeffs_upto(chunk, 14)
        q = [((-1) ** k) * E[:, k, :] for k in range(15)]
        for m in range(1, 8):
            qm, qm1 = q[m], q[m - 1]
            assert not (~qm.any(axis=1) & ~qm1.any(axis=1)).any()          # no double gap
            for c in range(32):
                assert (negarot(qm1, c) + qm).any(axis=1).all(), (i, m, c)  # ratio never in mu_32
    print("claim 3: even windows empty: over all 723 280 U and m = 1..7, no root-of-unity ratio, no double gap")


if __name__ == "__main__":
    claim_descent()
    claim_odd_factorisation()
    claim_even_empty()
    print("o026yv: all claims hold. The prize is not proved.")
