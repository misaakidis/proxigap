"""o026tf -- the exact half in the horizon model at conductor 16 (framework section 374).
Horizon model: configurations are the t-subsets E of Z/N (t = N/2 - 2; N = 16, t = 6, all 8008), a pencil is a pair of words C_1, C_2 in
Z[Z/N][X], its rows are R_i = C_i L_E with L_E = prod (1 + y^m X) computed in the integer group ring Z[Z/N] (histogram coefficients), and
the witness condition is the rung-two minor Q = R_1[n] R_2[n-2] - R_1[n-2] R_2[n] (n = t/2 + 1 = 4) vanishing in Z[zeta_N], i.e. its
histogram being N/2-periodic.  Exact arithmetic, no prime.

Claims.
  (1) [P]+[T] the fully paired configurations (3 antipodal pairs, C(8,3) = 56) have an even locator, so their odd records vanish and
          they are witnesses of every pencil whose minor e_(n-k_1) e_(n-2-k_2) - e_(n-2-k_1) e_(n-k_2) has an odd index in each
          product (every shift pair except (0,2), whose minor e_4 - e_2^2 is a relation among even records: only 8 of the 56).
  (2) [T] untuned monomial pencils (C_i = X^(k_i)): exact zero sets of sizes 56, 104, 56, 56, 56, 56 for shift pairs (0,1), (0,2), (0,3),
          (1,2), (1,3), (2,3): the paired stratum only, except (0,2) whose minor e_4 - e_2^2 has 96 further zeros on the two-pair stratum, a
          small-conductor vanishing-sum family.
  (3) [P]+[T] tuned monomial pencils (C_i = X^(k_i)(1 + y^(x0) X), words sharing the point factor): zero sets 122, 38, 0, 266, 0, 0; the
          (1,2) pencil's minor is e_3(E') - e_1(E') e_2(E') for the multiset E' = E + {x0}, and (a+b+c)(ab+bc+ca) - abc = (a+b)(b+c)(c+a)
          makes every E = pairs + {-x0, v} a witness: 56 paired plus 210 = C(7,2) * 10 two-pair configurations with the antipode of the
          tuned point as a single and the other single free; their ratios collapse: gamma = v on the 210 and gamma = x0 on the 56, so the
          266 witnesses carry exactly 11 distinct ratios.
  (4) [T] the first-turn zero sets (modulo 2, sheets forgotten) of the untuned pencils are 56, 728, 56, 56, 936, 56: equal to the exact
          zero sets for the odd-difference pencils and loose (728, 936 against 104, 56) for the even-difference ones -- the first turn is
          an upper bound on the exact half, tight exactly when the minor pairs an even with an odd index.
Runtime: about 1 min.
"""
import itertools
import time

import numpy as np

N, t = 16, 6
n = t // 2 + 1
FAM = list(itertools.combinations(range(N), t))


def gr_mul(a, b):
    out = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
    for k in range(N):
        out += np.roll(a, k, axis=-1) * b[..., k:k + 1]
    return out


def locator(E):
    L = np.zeros((t + 1, N), dtype=np.int64)
    L[0, 0] = 1
    for m in E:
        new = L.copy()
        new[1:] += np.roll(L[:-1], m, axis=1)
        L = new
    return L


LOCS = np.stack([locator(E) for E in FAM])
F = LOCS.shape[0]


def rows_all(C):
    d = len(C) - 1
    R = np.zeros((F, t + d + 1, N), dtype=np.int64)
    for i, ci in enumerate(C):
        if ci.any():
            R[:, i:i + t + 1] += gr_mul(LOCS, ci)
    return R


def word(k, x0=None):
    C = [np.zeros(N, dtype=np.int64) for _ in range(k + 1)]
    C[k][0] = 1
    if x0 is None:
        return C
    D = [np.zeros(N, dtype=np.int64) for _ in range(k + 2)]
    for i in range(k + 1):
        D[i] += C[i]
        D[i + 1] += np.roll(C[i], x0)
    return D


def zero_set(C1, C2):
    R1, R2 = rows_all(C1), rows_all(C2)
    Q = gr_mul(R1[:, n], R2[:, n - 2]) - gr_mul(R1[:, n - 2], R2[:, n])
    exact = np.all(Q[:, :N // 2] == Q[:, N // 2:], axis=1)
    first = np.all(((Q[:, :N // 2] + Q[:, N // 2:]) % 2) == 0, axis=1)
    return exact, first, R1, R2


def run():
    t0 = time.time()
    pairs = np.array([sum(((m + N // 2) % N) in E for m in E) // 2 for E in FAM])
    assert int((pairs == 3).sum()) == 56
    shifts = list(itertools.combinations(range(4), 2))
    un, tu, first_sizes = [], [], []
    x0 = 3
    for k1, k2 in shifts:
        ex, fi, _, _ = zero_set(word(k1), word(k2))
        assert int(ex[pairs == 3].sum()) == (8 if (k1, k2) == (0, 2) else 56)  # (1)
        un.append(int(ex.sum()))
        first_sizes.append(int(fi.sum()))
        ex2, _, R1, R2 = zero_set(word(k1, x0), word(k2, x0))
        tu.append(int(ex2.sum()))
        if (k1, k2) == (1, 2):
            star = (x0 + N // 2) % N
            fam_pred = np.array([(star in E) and (x0 not in E) and (pairs[i] == 2) for i, E in enumerate(FAM)])
            assert int(fam_pred.sum()) == 210 and np.array_equal(ex2, fam_pred | (pairs == 3))  # (3): the family
            # ratios: gamma = R1[n]/R2[n] in Z[zeta]: check R1[n] = gamma R2[n] with gamma = y^v (v the free single) or y^star
            ok = 0
            for i in np.where(ex2)[0]:
                E = FAM[i]
                v = [m for m in E if m != star and ((m + N // 2) % N) not in E] if pairs[i] == 2 else [x0]
                g = v[0]
                lhs, rhs = R1[i, n], np.roll(R2[i, n], g)
                ok += np.array_equal(lhs[:N // 2] - lhs[N // 2:], rhs[:N // 2] - rhs[N // 2:])
            assert ok == 266  # (3): ratio collapse to 11 values
    assert un == [56, 104, 56, 56, 56, 56] and tu == [122, 38, 0, 266, 0, 0], (un, tu)  # (2), (3)
    assert first_sizes == [56, 728, 56, 56, 936, 56]  # (4)
    print(f"untuned monomial pencils: exact zeros {un} (first-turn zeros {first_sizes}); tuned at x0 = {x0}: {tu}; the (1,2) tuned family = "
          f"pairs + {{-x0, v}} with v free, 266 witnesses and 11 distinct ratios (gamma = v, or x0 on the paired stratum)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
