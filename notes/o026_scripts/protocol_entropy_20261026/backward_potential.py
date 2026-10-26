"""Check the backward weighted-agreement lemma and its finite certificate.

Companion to section 21 of RSB_SIMPLE_GLASSES_STARK_20261026.md.
Runtime: seconds with numpy. No long scratch run is used.

Over F_17 and mu_8, test weighted agreement against all 83,521 degree-<4
codewords, and all 289 degree-<2 folded codewords, for specified random
states and every field challenge. Check the exact exceptional-challenge
set from all three-point interpolation residuals. Include arbitrary
post-challenge intermediate words and verify the weighted domination.

Then verify by exact integer/rational arithmetic the certificate for the
ideal public-coin protocol on mu_256 over the BLS12-381 scalar field:
initial distance >31/64 from RS_<128 and 133 independent uniform query
paths imply acceptance <=2^-128. This does not certify Fiat-Shamir,
Merkle binding, batching or an AIR reduction. A 132-query failure below
means failure of this bound, not a demonstrated attack.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, log2

import numpy as np


def check_one_step():
    q, n, k, omega = 17, 8, 4, 9
    m, kp = n // 2, k // 2
    x = [pow(omega, j, q) for j in range(n)]
    y = [pow(omega * omega % q, j, q) for j in range(m)]
    inv2 = pow(2, -1, q)
    coeffs = np.array(list(product(range(q), repeat=k)), dtype=np.int64)
    code = coeffs @ np.array([[pow(z, j, q) for z in x] for j in range(k)]) % q
    folded_coeffs = np.array(list(product(range(q), repeat=kp)), dtype=np.int64)
    folded_code = folded_coeffs @ np.array([[pow(z, j, q) for z in y] for j in range(kp)]) % q
    rng = np.random.default_rng(20261026)
    checked = 0
    for _ in range(24):
        v = rng.integers(0, q, size=n)
        mu = rng.integers(0, 5, size=n)
        weight = mu[:m] + mu[m:]
        even = (v[:m] + v[m:]) * inv2 % q
        odd = np.array([(int(v[j]) - int(v[j+m])) * inv2 * pow(x[j], -1, q) % q for j in range(m)])
        initial_agreement = int(np.max((code == v) @ mu))
        exceptions = set()
        for support in combinations(range(m), kp + 1):
            lam = []
            for j in support:
                den = 1
                for h in support:
                    if h != j:
                        den = den * (y[j] - y[h]) % q
                lam.append(pow(den, -1, q))
            e = sum(c * int(even[j]) for c, j in zip(lam, support)) % q
            o = sum(c * int(odd[j]) for c, j in zip(lam, support)) % q
            if o:
                exceptions.add(-e * pow(o, -1, q) % q)
        assert len(exceptions) <= comb(m, kp + 1)
        for gamma in range(q):
            folded = (even + gamma * odd) % q
            scores = (folded_code == folded) @ weight
            folded_agreement = int(np.max(scores))
            if gamma not in exceptions:
                assert folded_agreement <= initial_agreement
            # The maximizing next codeword attains the projected score.
            next_word = folded_code[int(np.argmax(scores))]
            next_mu = weight * (next_word == folded)
            assert int(np.max((folded_code == next_word) @ next_mu)) == folded_agreement
            # Other next commitments cannot exceed that score.
            for _ in range(4):
                u = rng.integers(0, q, size=m)
                next_mu = weight * (u == folded)
                assert int(np.max((folded_code == u) @ next_mu)) <= folded_agreement
            checked += 1
    print(f'One-step weighted potential: {checked} state/challenge pairs checked.')


def certificate(n, k, q, agreement, queries):
    counts = []
    good_probability = Fraction(1)
    while k > 1:
        count = comb(n // 2, k // 2 + 1)
        counts.append(count)
        good_probability *= 1 - min(Fraction(1), Fraction(count, q))
        n //= 2
        k //= 2
    initial_agreement = Fraction(*agreement)
    upper = 1 - good_probability + good_probability * initial_agreement**queries
    return upper, counts


def check_certificate():
    q = int('73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001', 16)
    assert (q - 1) % 256 == 0
    upper, counts = certificate(256, 128, q, (131, 256), 133)
    assert len(counts) == 7
    assert counts[0] == comb(128, 65)
    assert sum(counts) < q
    assert upper <= Fraction(1, 2**128)
    previous, _ = certificate(256, 128, q, (131, 256), 132)
    assert previous > Fraction(1, 2**128)
    print('Exact 256-point certificate: PASS at 133 queries.')
    print(f'Computed upper bound: {-log2(float(upper)):.6f} bits; 132 queries do not pass this bound.')
    print(f'Exception-count entropy: {log2(sum(counts)):.6f} bits.')
    # The bound must become vacuous once a round's support count exceeds q.
    larger, _ = certificate(512, 256, q, (131, 256), 133)
    deployed, _ = certificate(2**20, 2**19, q, (131, 256), 133)
    assert larger > Fraction(1, 2**128)
    assert deployed == 1


if __name__ == '__main__':
    check_one_step()
    check_certificate()
