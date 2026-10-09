"""o026gq -- the staircase Schur P-function and its branching recursion (framework note, sections 12-13).

Schur Q-functions from Schur's Pfaffian formula, Q_lambda = Pf[Q_(l_i, l_j)], Q_(a,b) = q_a q_b + 2 sum_{i=1}^{b} (-1)^i q_{a+i} q_{b-i},
q_n defined by prod_j (1 + x_j z)/(1 - x_j z) = sum_n q_n z^n; P_lambda = Q_lambda / 2^{l(lambda)}.  The sixteen shapes are the strict
partitions inside the staircase delta = (4, 3, 2, 1), i.e. the subsets of {1, 2, 3, 4}.

Claims.
  (1) [T] P_delta(x_1..x_5) = prod_{a<b} (x_a + x_b) (five random complex points, relative error < 1e-12), and P_mu is symmetric.
  (2) [T] Branching of the staircase, coefficients exactly 1:  P_delta(X, y) = sum_{j=0}^{4} y^j P_{delta minus the part j}(X)
          (j = 0 meaning delta itself), verified as a polynomial identity in 6 + 1 variables to 1e-10.  Since y^j is a unit, the five
          candidate valuations for P_delta(X u y) do not depend on the new point: the new point is heard only through ties.
  (3) [T] P_(4,2,1) = e_1 * P_(3,2,1) as a polynomial identity in 4..7 variables (relative error < 1e-10).
  (4) [T] Exact, in Z[zeta_128] (n = 64), chiral admissible sets: for even |X| (4, 6, 8) v(P_delta(X)) = v(P_(3,2,1)(X)) in every case
          tested (the ratio a_0 is a unit), so P_delta(X u y) = P_(3,2,1)(X) * (y^4 + e_1(X) y^3 + b_2 y^2 + b_1 y + a_0) with a_0 a unit and
          e_1, b_1, b_2 of positive valuation: every even configuration acts on the next point as four virtual antipodes.
          For odd |X| (5, 7) the parity law v(P_delta) = E_min holds whenever the number of cheapest committees is odd.
Runtime: a few seconds.
"""
import itertools
import random
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
SHAPES = [tuple(sorted(s, reverse=True)) for r in range(5) for s in itertools.combinations((4, 3, 2, 1), r)]
DEG = 12


def qfuncs(xs, R):
    add, mul, scal, one, zero, power = R
    q = [one] + [zero] * DEG
    for x in xs:
        new = [zero] * (DEG + 1)
        for i in range(DEG + 1):
            if q[i] is zero:
                continue
            new[i] = add(new[i], q[i])
            for k in range(1, DEG + 1 - i):
                new[i + k] = add(new[i + k], scal(2, mul(q[i], power(x, k))))
        q = new
    return q


def Q2(a, b, q, R):
    add, mul, scal, one, zero, power = R
    if b == 0:
        return q[a]
    acc = mul(q[a], q[b])
    for i in range(1, b + 1):
        acc = add(acc, scal(2 * (-1) ** i, mul(q[a + i], q[b - i])))
    return acc


def Qshape(lam, q, R):
    add, mul, scal, one, zero, power = R
    if len(lam) == 0:
        return one
    if len(lam) == 1:
        return q[lam[0]]
    if len(lam) == 2:
        return Q2(lam[0], lam[1], q, R)
    pad = tuple(lam) + ((0,) if len(lam) == 3 else ())
    m = {(i, j): Q2(pad[i], pad[j], q, R) for i in range(4) for j in range(i + 1, 4)}
    return add(add(mul(m[(0, 1)], m[(2, 3)]), scal(-1, mul(m[(0, 2)], m[(1, 3)]))), mul(m[(0, 3)], m[(1, 2)]))


def P_all(xs, R, div2):
    q = qfuncs(xs, R)
    return {mu: div2(Qshape(mu, q, R), len(mu)) for mu in SHAPES}


RC = (lambda a, b: a + b, lambda a, b: a * b, lambda c, a: c * a, 1.0 + 0j, 0.0 + 0j, lambda x, k: x**k)
div2c = lambda v, l: v / 2**l


def rand_pts(rng, m):
    return [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(m)]


def esym(xs):
    e = [1.0 + 0j]
    for x in xs:
        e = [e[0]] + [e[k] + x * e[k - 1] for k in range(1, len(e))] + [x * e[-1]]
    return e


def claim_1(rng):
    xs = rand_pts(rng, 5)
    P = P_all(xs, RC, div2c)
    prod = 1
    for a, b in itertools.combinations(xs, 2):
        prod *= a + b
    assert abs(P[(4, 3, 2, 1)] - prod) / abs(prod) < 1e-12
    xs = rand_pts(rng, 7)
    P1 = P_all(xs, RC, div2c)
    ys = xs[:]
    rng.shuffle(ys)
    P2 = P_all(ys, RC, div2c)
    assert max(abs(P1[m] - P2[m]) / (abs(P1[m]) + 1e-300) for m in SHAPES) < 1e-10
    return True


def claim_2(rng):
    worst = 0.0
    for _ in range(20):
        X = rand_pts(rng, 6)
        y = rand_pts(rng, 1)[0]
        PX, PXy = P_all(X, RC, div2c), P_all(X + [y], RC, div2c)
        rhs = PX[(4, 3, 2, 1)] + y * PX[(4, 3, 2)] + y**2 * PX[(4, 3, 1)] + y**3 * PX[(4, 2, 1)] + y**4 * PX[(3, 2, 1)]
        worst = max(worst, abs(PXy[(4, 3, 2, 1)] - rhs) / abs(PXy[(4, 3, 2, 1)]))
    assert worst < 1e-10, worst
    return worst


def claim_3(rng):
    worst = 0.0
    for N in (4, 5, 6, 7):
        for _ in range(10):
            X = rand_pts(rng, N)
            P = P_all(X, RC, div2c)
            e1 = esym(X)[1]
            worst = max(worst, abs(P[(4, 2, 1)] - e1 * P[(3, 2, 1)]) / abs(P[(4, 2, 1)]))
    assert worst < 1e-10, worst
    return worst


def claim_4(rng, n=64):
    C = Cyc(n)
    RZ = (C.add, C.mul, C.scal, C.mono(0), [0] * n, lambda k, e: C.mono(k * e))

    def div2z(v, l):
        for _ in range(l):
            assert all(c % 2 == 0 for c in v)
            v = [c // 2 for c in v]
        return v

    ks_all = [k for k in range(1, 2 * n, 4)]
    adm = lambda kk: all(k % 4 == 1 for k in kk) and len({k % n for k in kk}) == len(kk)
    energy = lambda S: sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))
    even_ok, odd_parity = 0, 0
    for N in (4, 6, 8):
        for _ in range(4):
            while True:
                ks = rng.sample(ks_all, N)
                if adm(ks):
                    break
            P = P_all(ks, RZ, div2z)
            assert C.val(P[(4, 3, 2, 1)]) == C.val(P[(3, 2, 1)]), ("(4) even", ks)
            assert C.val(P[(4, 3, 2)]) > C.val(P[(3, 2, 1)]) and C.val(P[(4, 3, 1)]) > C.val(P[(3, 2, 1)]), ("(4) b small", ks)
            even_ok += 1
    for N in (5, 7):
        for _ in range(4):
            while True:
                ks = rng.sample(ks_all, N)
                if adm(ks):
                    break
            P = P_all(ks, RZ, div2z)
            Emin = min(energy(S) for S in itertools.combinations(ks, 5))
            cnt = sum(1 for S in itertools.combinations(ks, 5) if energy(S) == Emin)
            v = C.val(P[(4, 3, 2, 1)])
            assert v >= Emin and (cnt % 2 == 0 or v == Emin), ("(4) parity", ks, v, Emin, cnt)
            odd_parity += 1
    return even_ok, odd_parity


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(11)
    print(f"(1) P_delta(x1..x5) = chord product, symmetry: {claim_1(rng)}")
    print(f"(2) staircase branching with unit coefficients: max rel error {claim_2(rng):.1e}")
    print(f"(3) P_421 = e_1 P_321: max rel error {claim_3(rng):.1e}")
    e, o = claim_4(rng)
    print(f"(4) exact at n = 64: v(P_delta) = v(P_321) on {e} even sets; parity law on {o} odd sets")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
