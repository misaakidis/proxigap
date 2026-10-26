"""Exact finite-grid backward bound with interpolation-support multiplicity.

Companion to section 22 of RSB_SIMPLE_GLASSES_STARK_20261026.md.
The theorem is parametric in n,k,q,t and the initial agreement budget.
Dyadic rounding is upward throughout; the numerical certificate is not a
floating-point quadrature. This checks a sufficient interactive proximity
bound, not a sharp threshold or Fiat-Shamir soundness.

Runtime: seconds to minutes, depending on n and the number of query counts.
No longer scratch run is used. numpy is used only in the small-field check.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, log2

import numpy as np


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def ceil_div(a, b):
    return (a + b - 1) // b


def transition_data(n, ni, ki):
    m, h = ni // 2, ki // 2
    cap = n // m
    total = comb(m, h + 1)
    # D_h(ms) = C(floor(ms),h) + frac(ms) C(floor(ms),h-1).
    denom = [0] * (n + 1)
    for j in range(1, n + 1):
        whole, rem = divmod(j, cap)
        denom[j] = cap * choose(whole, h) + rem * choose(whole, h - 1)
    numerator = (h + 1) * total * cap**2
    return total, numerator, denom


def propagate(values, n, ni, ki, q, scale):
    total, numerator, denom = transition_data(n, ni, ki)
    coarse_count = min(q, total)
    increments = [0] + [values[j] - values[j - 1] for j in range(1, n + 1)]
    out = [0] * (n + 1)
    for a in range(n + 1):
        acc = 0
        for j in range(a + 1, n + 1):
            if increments[j] == 0:
                continue
            d = (j - a) * denom[j]
            count = coarse_count if d == 0 else min(coarse_count, numerator // d)
            probability = ceil_div(count * scale, q)
            acc += increments[j] * probability
        out[a] = min(scale, values[a] + ceil_div(acc, scale))
    assert all(out[a] <= out[a + 1] for a in range(n))
    assert all(values[a] <= out[a] for a in range(n + 1))
    return out


def bound(n, k, q, t, agreement, precision=256):
    assert n & (n - 1) == 0 and k & (k - 1) == 0
    assert 2 <= k <= n // 2 and 0 <= agreement <= n
    scale = 1 << precision
    denominator = n**t
    values = [ceil_div(a**t * scale, denominator) for a in range(n + 1)]
    rounds = []
    ni, ki = n, k
    while ki > 1:
        rounds.append((ni, ki))
        ni //= 2
        ki //= 2
    for ni, ki in reversed(rounds):
        values = propagate(values, n, ni, ki, q, scale)
    return values[agreement], scale


def check_small_field(q=17, n=8, k=4, omega=9, cases=32):
    m, h = n // 2, k // 2
    x = [pow(omega, j, q) for j in range(n)]
    y = [pow(omega * omega % q, j, q) for j in range(m)]
    code = np.array(list(product(range(q), repeat=k)), dtype=np.int64)
    code = code @ np.array([[pow(z, j, q) for z in x] for j in range(k)]) % q
    fc = np.array(list(product(range(q), repeat=h)), dtype=np.int64)
    fc = fc @ np.array([[pow(z, j, q) for z in y] for j in range(h)]) % q
    rng = np.random.default_rng(22026)
    total, numerator, denom = transition_data(n, n, k)
    inv2 = pow(2, -1, q)
    checked = 0
    # Reachable first-step caps mu<=1; arbitrary erasures are included.
    for case in range(cases):
        initial_n = n if case < cases // 2 else 4 * n
        weight_cap = initial_n // n
        total, numerator, denom = transition_data(initial_n, n, k)
        v = rng.integers(0, q, size=n)
        mu = rng.integers(0, weight_cap + 1, size=n)
        w = mu[:m] + mu[m:]
        a = int(np.max((code == v) @ mu))
        e = (v[:m] + v[m:]) * inv2 % q
        o = np.array([(int(v[j]) - int(v[j+m])) * inv2 * pow(x[j], -1, q) % q for j in range(m)])
        scores = []
        for gamma in range(q):
            folded = (e + gamma * o) % q
            scores.append(int(np.max((fc == folded) @ w)))
        for j in range(a + 1, initial_n + 1):
            actual = Fraction(sum(z >= j for z in scores), q)
            d = (j - a) * denom[j]
            upper = min(Fraction(1), Fraction(total, q))
            if d:
                upper = min(upper, Fraction(numerator // d, q))
            assert actual <= upper, (v, mu, a, j, actual, upper)
            checked += 1
    # Symmetric-polynomial weighted count: verify the exact lower bound.
    for _ in range(100):
        weights = [Fraction(int(z), 8) for z in rng.integers(0, 3, size=4)]
        for mask in range(16):
            selected = [weights[j] for j in range(4) if mask >> j & 1]
            s = sum(selected)
            whole, rem = divmod(s, Fraction(1, 4))
            lower = Fraction(choose(int(whole), 2), 16) + rem * choose(int(whole), 1) / 4
            exact = sum((a*b for a,b in combinations(selected, 2)), Fraction(0))
            assert exact >= lower
    print(f'Small-field transition tails at (n,k)=({n},{k}): {checked} thresholds checked; weighted symmetric-polynomial bound passes.')


def run_examples():
    q = int('73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001', 16)
    for n, trials in ((256, (132, 133)), (512, (133, 134)), (1024, (206, 207))):
        agreement = 33 * n // 64 - 1
        for t in trials:
            units, scale = bound(n, n // 2, q, t, agreement)
            passed = units * (1 << 128) <= scale
            expected = t >= {256: 133, 512: 134, 1024: 207}[n]
            assert passed == expected
            bits = -log2(units / scale) if units else float('inf')
            print(f'n={n}, t={t}, initial agreement<={agreement}/{n}: {bits:.6f} bits, pass128={passed}', flush=True)
    for k, t, expected in ((256, 86, False), (256, 87, True), (128, 45, False), (128, 46, True)):
        n = 1024
        agreement = k + n // 64 - 1
        units, scale = bound(n, k, q, t, agreement)
        assert (units * (1 << 128) <= scale) == expected
        print(f'n={n}, rate={k}/{n}, t={t}: {-log2(units/scale):.6f} bits, pass128={units*(1<<128)<=scale}', flush=True)
    # Sanity: constant interpolation-check values cannot create false precision.
    for t in (5, 8):
        units, scale = bound(8, 4, 17, t, 5, precision=128)
        exact = 1-Fraction(16,17)**2+Fraction(16,17)**2*Fraction(1,2)**t
        assert Fraction(units, scale) >= exact


if __name__ == '__main__':
    check_small_field()
    check_small_field(n=16, k=4, omega=3, cases=16)
    check_small_field(n=8, k=2, omega=9, cases=16)
    run_examples()
