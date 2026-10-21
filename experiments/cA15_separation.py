#!/usr/bin/env python3
r"""cA15 -- singles and doubles separate: a bad set is its doubles' half-scale window meeting a subspace made by its singles
(section CA21 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 30 s.

Monomial line (c1, c2) with d = c2 - c1 even, margin a, T = D u S with D the doubles (antipodal, D = lift of Q in mu_{N/2}) and S the s singles.
By CA19(a), W_a(T) = W_{a+s}(D) B(S).  The odd e_m(D) vanish, so both rows of W_{a+s}(D) live on one parity class of the a + s positions
(d even); restricted there they are, up to signs, the half-window of Q at N/2.  Put
    V(S) = { right-parity part of rho : rho = sum_{x in S} c_x nu(x), rho vanishing on the wrong parity },  nu(x) = (1, -x, x^2, ...).

Claims asserted:

 (1) [P] Separation lemma.  T is bad iff rank W_{a+s}(D) <= 1 (then D is bad at margin a + s and T is a cylinder over D), or the row space of the
     half-window of D meets V(S) nontrivially.  Checked on every set and every d-even line at N = 16, margins 2 and 3 (numerically at the principal
     embedding; badness exact).
 (2) [P] dim V(S) = max(0, (s - a)/2).  (The wrong-parity conditions are (a+s)/2 independent moment conditions on the squares w_x = x^2.)  Hence:
     s <= a forces V(S) = 0, so every bad set with at most a singles is a cylinder over its doubles (CA19(f), new proof), and a rigid set has
     s = 0 or s >= a + 2.  Checked with (1).
 (3) [P] For s = a + 2, V(S) is the line spanned by the divided differences v_i = sum_x x^{+-1} w_x^i / W'(w_x) (W(z) = prod (z - w_x)), the sign of
     the exponent fixed by the parity class.  Checked numerically on random S at N = 32, 64.

The prize is not proved.
"""
import cmath
import itertools
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402


def num(v, N):
    z = cmath.exp(2j * cmath.pi / N)
    return sum(c * z ** i for i, c in enumerate(v))


def rank(A, tol=1e-7):
    if A.size == 0:
        return 0
    s = np.linalg.svd(A, compute_uv=False)
    return int((s > tol * max(1, s[0])).sum())


def vspace(xs, n, right, wrong):
    s = len(xs)
    if not s:
        return np.zeros((len(right), 0))
    Nu = np.array([[(-x) ** j for x in xs] for j in range(n)])
    K = Nu[wrong, :]
    if K.shape[0]:
        _, sv, vh = np.linalg.svd(K)
        r = int((sv > 1e-7 * max(1, sv[0])).sum())
        ker = vh[r:].conj().T
    else:
        ker = np.eye(s)
    return Nu[right, :] @ ker


def check_separation():
    N, h = 16, 8
    z = cmath.exp(2j * cmath.pi / N)
    n_checks = 0
    for a in (2, 3):
        t = h - a
        for T in itertools.combinations(range(N), t):
            Ts = set(T)
            S = [x for x in T if (x + h) % N not in Ts]
            D = [x for x in T if (x + h) % N in Ts]
            s = len(S)
            ET = evecs(list(T), N, t)
            eD = [num(v, N) for v in evecs(D, N, len(D))]
            E = lambda k: eD[k] if 0 <= k < len(eD) else 0
            xs = [z ** x for x in S]
            for c1 in range(t + a):
                for c2 in range(c1 + 1, t + a):
                    d = c2 - c1
                    if d % 2:
                        continue
                    n = a + s
                    pC = len(D) - c1
                    W = np.array([[E(pC + j) for j in range(n)], [E(pC - d + j) for j in range(n)]])
                    right = [j for j in range(n) if (pC + j) % 2 == 0]
                    wrong = [j for j in range(n) if (pC + j) % 2]
                    assert all(abs(W[r][j]) < 1e-9 for r in range(2) for j in wrong)
                    V = vspace(xs, n, right, wrong)
                    dimV = rank(V)
                    assert dimV == max(0, (s - a) // 2)
                    crit = rank(W) <= 1 or (dimV > 0 and rank(np.hstack([W[:, right].T, V])) < 2 + dimV)
                    assert crit == is_bad(ET, N, t, a, c1, c2), (a, T, c1, c2)
                    n_checks += 1
    print("(1)(2) N = 16, margins 2, 3: separation criterion = exact badness and dim V(S) = max(0, (s-a)/2) on %d (set, line) pairs" % n_checks)


def check_divided_differences():
    rng = random.Random(4)
    n_checks = 0
    for N in (32, 64):
        h = N // 2
        z = cmath.exp(2j * cmath.pi / N)
        for _ in range(30):
            a = rng.randrange(2, 5)
            s = a + 2
            cls = rng.sample(range(h), s)
            S = [c + h * rng.randrange(2) for c in cls]
            xs = [z ** x for x in S]
            ws = [x * x for x in xs]
            n = a + s
            for j0 in (0, 1):
                right = [j for j in range(n) if j % 2 == j0]
                wrong = [j for j in range(n) if j % 2 != j0]
                V = vspace(xs, n, right, wrong)
                assert rank(V) == 1
                Wp = [np.prod([w - u for u in ws if u is not w]) for w in ws]
                e = -1 if j0 == 0 else 1
                v = np.array([sum(x ** e * w ** i / wp for x, w, wp in zip(xs, ws, Wp)) for i in range(len(right))])
                assert rank(np.hstack([V, v.reshape(-1, 1)])) == 1
                n_checks += 1
    print("(3) s = a + 2: V(S) is spanned by the divided differences sum_x x^{-+1} w_x^i / W'(w_x): %d checks at N = 32, 64" % n_checks)


if __name__ == "__main__":
    check_separation()
    check_divided_differences()
    print("cA15: all claims hold.")
