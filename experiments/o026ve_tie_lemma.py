#!/usr/bin/env python3
"""
o026ve — the tie lemma: positive-dimensional zeros of an elementary symmetric function are towers of ties over isolated cores, each tie
imposing a linear system on the core's elementary symmetric functions (round note §197).

Runtime: about 2 s.  numpy only.

Setting.  For a finite set (multiset) B of nonzero points and a one-parameter torus orbit X(y) = {x_i y^{v_i}} (all v_i != 0, the moving
points), e_j(B ⊔ X(y)) = sum_k e_{j-k}(B) e_k(X(y)), and grouping the subsets S of X by their weight v(S) = sum_{i in S} v_i,
    e_j(B ⊔ X(y)) = sum_m y^m C_m,   C_m = sum_{S : v(S) = m} e_{j-|S|}(B) x^S.

Claims.
(1) [P] Tie lemma.  B ⊔ X(y) is a zero of e_j for every y iff C_m = 0 for every weight m.  The top weight m_max = sum of the positive v_i is
    attained only by S_+ = {v_i > 0}, so every tie forces e_{j-|S_+|}(B) = 0 (when j >= |S_+|): the core is a zero one or more degrees lower.
    Iterating, every zero of e_j on a positive-dimensional torsion coset is a tower of ties over a core that is an isolated zero of some
    e_{j*}, or over a core on which the induced conditions hold by symmetry.
(2) [P] The conditions for the tie types met so far (checked numerically on random complex cores and random tie data):
    free point x (v = 1):                      e_j(B) = e_{j-1}(B) = 0                                  (2 conditions; the padding lemma)
    free antipodal pair {y, -y} (v = (1, 1)):    e_j(B) = e_{j-2}(B) = 0                                  (the weight-1 terms cancel)
    free mu_M-coset c mu_M (v = (1, ..., 1)):     e_j(B) = e_{j-M}(B) = 0
    mirror pair of fixed product c, {x y, c/(x y)} (v = (1, -1)):  e_{j-1}(B) = 0 and e_j(B) + c e_{j-2}(B) = 0  (round note §196(c))
    m mirror pairs about one centre c:         e_{j-m+i}(B) = -c^i e_{j-m-i}(B), i = 0..m (a c-anti-palindromic window; m + 1 conditions)
    two mirror pairs about distinct centres c1 != c2: e_{j-1} = e_{j-2} = e_{j-3} = 0 and e_j + c1 c2 e_{j-4} = 0 (4 conditions, against 3 for one
    centre): a second centre costs one more vanishing on the core.  The m-pair and two-centre rows assume independent weights (no
    collisions among subset weights); both have constructed positive cores with perturbed controls.
(3) [D] So the recursion closes in one class: linear systems on the elementary symmetric functions of a core.  Positive-dimensional
    families are towers of ties; the open counting question (A_spor') is the number of isolated cores satisfying the induced systems,
    summed over the levels of the tower: G's single target Z(N', t', j) generalised to Z(N', t', L) for a linear system L.

The prize is not proved.
"""
import itertools

import numpy as np

rng = np.random.default_rng(197)


def esym(points, jmax):
    c = np.array([1.0 + 0j])
    for p in points:
        c = np.convolve(c, np.array([1.0, p]))
    out = np.zeros(jmax + 1, dtype=complex)
    out[: min(len(c), jmax + 1)] = c[: jmax + 1]
    return out


def coeffs_in_y(B, xs, vs, j):
    """C_m for e_j(B ⊔ {x_i y^{v_i}}), by evaluating at roots of unity in y and an inverse DFT"""
    span = sum(abs(v) for v in vs)
    L = 2 * span + 1
    ys = np.exp(2j * np.pi * np.arange(L) / L)
    vals = np.array([esym(list(B) + [x * y ** v for x, v in zip(xs, vs)], j)[j] for y in ys])
    C = {}
    for m in range(-span, span + 1):
        C[m] = np.mean(vals * ys ** (-m))
    return C


def check(B, xs, vs, j, predicted):
    C = coeffs_in_y(B, xs, vs, j)
    e = esym(B, j)
    E = lambda i: e[i] if 0 <= i <= j else 0
    pred = predicted(E)
    for m, val in C.items():
        assert abs(val - pred.get(m, 0)) < 1e-8 * (1 + abs(val)), (vs, m, val, pred.get(m, 0))


def main():
    n = 0
    for _ in range(40):
        t0 = int(rng.integers(4, 10))
        B = list(rng.normal(size=t0) + 1j * rng.normal(size=t0))
        j = int(rng.integers(4, min(t0, 7) + 1))
        x = complex(rng.normal(), rng.normal())
        c = complex(rng.normal(), rng.normal())
        # free point
        check(B, [x], [1], j, lambda E: {0: E(j), 1: x * E(j - 1)})
        # antipodal pair
        check(B, [x, -x], [1, 1], j, lambda E: {0: E(j), 2: -x * x * E(j - 2)})
        # free mu_4 coset
        M = 4
        w = np.exp(2j * np.pi / M)
        check(B, [x * w ** k for k in range(M)], [1] * M, j, lambda E: {0: E(j), M: -(x ** M) * E(j - M)})
        # mirror pair of fixed product c
        check(B, [x, c / x], [1, -1], j, lambda E: {0: E(j) + c * E(j - 2), 1: x * E(j - 1), -1: (c / x) * E(j - 1)})
        # two mirror pairs, one centre / two centres: count the independent conditions on the core
        c2 = complex(rng.normal(), rng.normal())
        x2 = complex(rng.normal(), rng.normal())
        for cc2, expect in ((c, 3), (c2, 4)):
            # rank of the linear system in (e_j, ..., e_{j-4}) for two pairs (x, c/x), (x2, cc2/x2) with independent weights
            # (1, -1), (3, -3) (no collisions among subset weights)
            pts = [(x, 1), (c / x, -1), (x2, 3), (cc2 / x2, -3)]
            coef = {}
            for r in range(5):
                for S in itertools.combinations(range(4), r):
                    m = sum(pts[i][1] for i in S)
                    prod = np.prod([pts[i][0] for i in S]) if S else 1
                    coef.setdefault(m, np.zeros(5, dtype=complex))[r] += prod
            M_ = np.array(list(coef.values()))
            rank = np.linalg.matrix_rank(M_, tol=1e-9)
            assert rank == expect, (cc2 == c, rank)
        # m mirror pairs about one centre: the c-anti-palindromic window.  Weights 1, 3, 9 (balanced ternary) keep the pairs
        # independent.  Positive test: a core built as the root set of a polynomial whose coefficients satisfy the window;
        # negative test: the same core with one window coefficient perturbed.
        mm = int(rng.integers(1, 4))
        xs, vs = [], []
        for i in range(mm):
            xi = complex(rng.normal(), rng.normal())
            xs += [xi, c / xi]
            vs += [3 ** i, -(3 ** i)]
        tb = int(rng.integers(2 * mm + 2, 2 * mm + 7))
        jj = int(rng.integers(2 * mm, tb + 1))
        ecoef = np.concatenate([[1.0 + 0j], rng.normal(size=tb) + 1j * rng.normal(size=tb)])
        for i in range(mm + 1):
            lo, hi = jj - mm - i, jj - mm + i
            if i == 0:
                ecoef[jj - mm] = 0
            elif 0 <= lo and hi <= tb:
                ecoef[hi] = -(c ** i) * ecoef[lo]
        for positive in (True, False):
            ec = ecoef.copy()
            if not positive:
                ec[jj - mm] += 0.5
            roots = np.roots(ec[::-1])                      # E_B(z) = sum_k e_k z^k = prod (1 + b z): b = -1/root
            Bb = list(-1 / roots)
            C = coeffs_in_y(Bb, xs, vs, jj)
            identically = all(abs(v) < 1e-6 * (1 + max(abs(u) for u in C.values())) for v in C.values())
            assert identically == positive, (mm, positive)
        # two distinct centres: a constructed core satisfying the 4-condition system, and a perturbed control
        tb = int(rng.integers(6, 10))
        jj = int(rng.integers(4, tb + 1))
        ec = np.concatenate([[1.0 + 0j], rng.normal(size=tb) + 1j * rng.normal(size=tb)])
        ec[jj - 1] = ec[jj - 2] = ec[jj - 3] = 0
        ec[jj] = -c * c2 * ec[jj - 4]
        for positive in (True, False):
            e2 = ec.copy()
            if not positive:
                e2[jj - 2] += 0.5
            Bb = list(-1 / np.roots(e2[::-1]))
            C = coeffs_in_y(Bb, [x, c / x, x2, c2 / x2], [1, -1, 3, -3], jj)
            ident = all(abs(v) < 1e-6 * (1 + max(abs(u) for u in C.values())) for v in C.values())
            assert ident == positive, ("two centres", positive)
        n += 1
    print("(1)-(2) tie lemma and the condition formulas checked on %d random cores and tie data" % n)
    print("        one centre: 3 conditions, two distinct centres: 4 conditions on the core")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
