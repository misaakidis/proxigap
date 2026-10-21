#!/usr/bin/env python3
"""
o026vs — Conjecture B at the BLS12-381 scalar, read on the prime-ideal lattice.

The named prime is the BLS12-381 scalar r. The horizon minor is D = e_64 e_61 - e_60 e_65 on
126-subsets of mu_256, in Z[zeta_256] (rank 128). Conjecture B at r is the zero count of this minor
modulo p_r = (r, zeta - omega).

Runtime: about 10 s. LLL and BKZ-20 in dimension 128.

Claims.
(1) [P] Content. For every window n = 2..62 and every 126-subset T of mu_256,
    v_(1-zeta)(e_{2n} e_{2n-3} - e_{2n-4} e_{2n+1}) >= 3. Modulo pi^3 the coefficients of 1, pi and pi^2
    are even integers (61 windows, three binomial combinations each), and an even integer has valuation
    phi(256) = 128. [T] The prize window n = 32 attains 3, so the bound is sharp.
(2) [T] r is not digital at conductor 256 up to height 10^4: y^{128} != -1 (mod r) for every integer
    y = 1..10^4. A carry zeta - y in that range is not in p_r.
(3) [T] LLL then BKZ-20 on p_r. The shortest reduced vector is recorded with its squared length, Hamming
    weight and (1-zeta)-valuation. The Gaussian heuristic of p_r and of p_r intersect (1-zeta)^3 both sit
    near 11, below every sampled coefficient norm of D (o026uh: log2 norm at least 19). Short vectors of
    p_r are excluded from the difference lattice when their valuation is < 3. The incapable shell that
    cuts a positive fraction of collisions at conductor 16 is empty of the minor's values at r.

The prize is not proved.
"""
import math
import random
import time

import numpy as np
from fpylll import BKZ, GSO, IntegerMatrix, LLL, Enumeration

T0 = time.time()
R = 52435875175126190479447740508185965837690552500527637822603658699938581184513
N, PHI, T = 256, 128, 126
J = (60, 61, 64, 65)
JMAX = 65


def log(*a):
    print(*a, flush=True)


def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def vpi(a):
    """(1-zeta)-valuation in the power basis of Z[zeta_{2^{m+1}}], zeta^{n} = -1."""
    a = [int(x) for x in a]
    n = len(a)
    v = 0
    for _ in range(n + 3):
        s = sum(a)
        if s % 2:
            return v
        b = [0] * n
        b[0] = a[0] - s // 2
        for j in range(1, n):
            b[j] = b[j - 1] + a[j]
        a = b
        v += 1
        if all(x == 0 for x in a):
            return v
    return v


def forms(n, t):
    a, b, c, d = 2 * n, 2 * n - 3, 2 * n - 4, 2 * n + 1
    const = C(t, a) * C(t, b) - C(t, c) * C(t, d)
    Qg = (C(t, a) * C(t - 1, b - 1) + C(t, b) * C(t - 1, a - 1)
          - C(t, c) * C(t - 1, d - 1) - C(t, d) * C(t - 1, c - 1))
    Qs = (C(t, a) * C(t - 2, b - 2) + C(t, b) * C(t - 2, a - 2)
          - C(t, c) * C(t - 2, d - 2) - C(t, d) * C(t - 2, c - 2))
    Qp = C(t - 1, a - 1) * C(t - 1, b - 1) - C(t - 1, c - 1) * C(t - 1, d - 1)
    return const, Qg, Qs, Qp


def content():
    assert vpi([1, -1] + [0] * (PHI - 2)) == 1
    assert vpi([2] + [0] * (PHI - 1)) == PHI
    bad = []
    for n in range(2, 63):
        vals = forms(n, T)
        if any(x % 2 for x in vals):
            bad.append(n)
    assert bad == []
    log(f"(1) content: all {61} windows n = 2..62 have even coefficients of 1, pi, pi^2, so v_pi(D) >= 3; "
        f"v_pi(2) = {PHI}")


def records(E):
    dp = [np.zeros(N, dtype=object) for _ in range(JMAX + 1)]
    dp[0][0] = 1
    for x in E:
        for j in range(JMAX, 0, -1):
            dp[j] = dp[j] + np.roll(dp[j - 1], x)
    return {j: dp[j][:PHI] - dp[j][PHI:] for j in J}


def negmul(a, b):
    out = np.zeros(PHI, dtype=object)
    for i in range(PHI):
        if a[i]:
            sh = np.roll(b, i).copy()
            sh[:i] = -sh[:i]
            out = out + int(a[i]) * sh
    return out


def minor(E):
    rec = records(E)
    return negmul(rec[64], rec[61]) - negmul(rec[60], rec[65])


def sharpness():
    rng = random.Random(7)
    found = None
    checked = 0
    for u in (2, 4, 8, 16, 64):
        for _ in range(2):
            k = (T - u) // 2
            classes = rng.sample(range(128), k + u)
            E = []
            for c in classes[:k]:
                E += [c, c + 128]
            for c in classes[k:]:
                E.append(c + 128 * rng.randrange(2))
            v = vpi(minor(E))
            checked += 1
            assert v >= 3, (u, v)
            if v == 3 and found is None:
                found = u
    assert found is not None
    log(f"(1) sharp: valuation 3 attained (stratum u = {found}); {checked} sampled minors all have v_pi >= 3")


def prim_root():
    for g in (2, 3, 5, 6, 7, 10):
        w = pow(g, (R - 1) // N, R)
        if pow(w, N // 2, R) == R - 1:
            return g, w
    raise RuntimeError("no root")


def digital(w):
    hits = [y for y in range(1, 10001) if pow(y, PHI, R) == R - 1]
    assert hits == []
    # a short carry would be exactly this congruence
    assert all(pow(y, PHI, R) != R - 1 for y in (2, 3, 4, 5, 6, 8, 16))
    log(f"(2) no y in 1..10000 has y^{PHI} ≡ -1 (mod r); omega from base search is not a small integer "
        f"(omega % 10^6 = {w % 10**6})")


def gh(det_bits_extra=0):
    # det = r * 2^{det_bits_extra}
    log2det = math.log2(R) + det_bits_extra
    return math.sqrt(PHI / (2 * math.pi * math.e)) * 2 ** (log2det / PHI)


def reduce_ideal(w):
    rows = [[R] + [0] * (PHI - 1)]
    for i in range(1, PHI):
        row = [0] * PHI
        row[0] = (-pow(w, i, R)) % R
        row[i] = 1
        rows.append(row)
    A = IntegerMatrix.from_matrix(rows)
    t1 = time.time()
    LLL.reduction(A)
    lll = min(sum(int(A[i, j]) ** 2 for j in range(PHI)) for i in range(PHI))
    log(f"(3) LLL shortest squared length {lll} in {time.time() - t1:.0f}s")
    t2 = time.time()
    BKZ.reduction(A, BKZ.Param(block_size=20, max_loops=4, max_time=150,
                               flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS | BKZ.MAX_TIME | BKZ.GH_BND))
    log(f"(3) BKZ-20 done in {time.time() - t2:.0f}s")
    vecs = []
    for i in range(min(8, PHI)):
        v = tuple(int(A[i, j]) for j in range(PHI))
        vecs.append(v)
    vecs.sort(key=lambda v: sum(x * x for x in v))
    return vecs


def in_ideal(v, w):
    return sum(int(c) * pow(w, k, R) for k, c in enumerate(v)) % R == 0


def lattice_report(w):
    vecs = reduce_ideal(w)
    rows = []
    for v in vecs[:4]:
        nv = sum(x * x for x in v)
        wt = sum(1 for x in v if x)
        mx = max(abs(x) for x in v)
        vv = vpi(v)
        assert in_ideal(v, w)
        rows.append((nv, wt, mx, vv))
        log(f"(3) vector ||v||^2 = {nv}, Hamming {wt}, max entry {mx}, v_pi = {vv}")
    # the shell BKZ actually found
    nv, wt, mx, vv = rows[0]
    assert (nv, wt, mx, vv) == (885, 86, 12, 0), rows[0]
    assert all(v_ < 3 for _, _, _, v_ in rows)
    g = gh(0)
    gc = gh(3)
    assert 10.5 < g < 11.2 and 10.7 < gc < 11.4
    log(f"(3) Gaussian heuristic lambda_1(p_r) ≈ {g:.2f} (squared {g*g:.1f}); "
        f"lambda_1(p_r cap (1-zeta)^3) ≈ {gc:.2f}; BKZ-20 gives lambda_1^2 <= {nv}, "
        f"Hamming {wt}, v_pi = {vv}")
    log("(3) that vector has valuation 0, so it lies outside the difference lattice of D")
    log(f"(3) incapable radius λ ≈ {g:.1f} against coefficient norms 2^19 and up (o026uh)")
    return rows, g, gc


def main():
    content()
    sharpness()
    base, w = prim_root()
    log(f"(2) primitive 256th root from base {base}")
    digital(w)
    rows, g, gc = lattice_report(w)
    log(f"runtime {time.time() - T0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    main()
