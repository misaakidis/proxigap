"""o026sk -- (K1++) in the turn recursion: the records e_j(T) of NS1003 are the lane's objects in the frequency basis.  For T a subset of Z/2h
and zeta = zeta_2h = 1 + pi, e_j(T) = sum over j-subsets I of zeta^(sum I), so its pi-adic coefficients are the binomial moments
sum_I C(sum I, m) of the subset sums, its reduction modulo t^h + 1 is the antipodal imbalance vector Delta_j, and its valuation is the turn
recursion v = h r + J_r with 2^r the content of Delta_j and J_r the multiplicity of t = 1 of the primitive part mod 2.  (K1) of NS1003 is
Delta_j != 0, (K1++) is 8 does not divide Delta_j, i.e. r <= 2: the content never reaches three turns.  The defect census of NS1003 section 61 is
reproduced exactly with this machinery (framework section 249, places note section 16).

Claims.
  (1) [P] e_j(T) = sum_m pi^m sum_(|I| = j) C(sum I, m) (binomial theorem), and the reduced coefficient vector modulo t^h + 1 is Delta_j(m) =
          #{I : sum I = m mod 2h} - #{I : sum I = m + h mod 2h}.  [T] the folded vector and its Pascal-transform valuation agree with direct computation in Cyc on random T at h = 16.
  (2) [T] conductor 128 (h = 64): over every T = [0, 64) minus {0, w}, 1 <= w <= 63, and every layer 1 <= j <= 61, 3843 records: none vanishes,
          the turn histogram is {0: 3794, 1: 48, 2: 1}, and the single two-turn record is (w, j) = (32, 31) with v = 154 = 5h/2 - 6, as in
          NS1003 section 61(iii); v = h r + J_r on every record.
  (3) [D] identification: (K1++) is "r <= 2" for every pair-free T and j, a three-digit statement about the binomial moments of subset sums
          (Granville's three-bit windows), the same shape as the lane's half-turn ceiling for the certificate (section 244: one and two turns
          exact, deviations only at the third turn); the lane's ceiling bounds the third-turn excess of the certificate by a half turn, (K1++)
          says the records never reach a third turn.  Not proved.
Runtime: about 1 min.
"""
import itertools
import random
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def records(T, h):
    """e_j(T) for all j as integer vectors over Z[t]/(t^(2h) - 1): coefficient arrays of length 2h."""
    n2 = 2 * h
    E = [np.zeros(n2, dtype=object)]
    E[0][0] = 1
    for a in T:
        new = [e.copy() for e in E] + [np.zeros(n2, dtype=object)]
        for j in range(len(E)):
            new[j + 1] = new[j + 1] + np.roll(E[j], a)
        E = new
    return E


def reduce_fold(vec, h):
    return [int(vec[m] - vec[m + h]) for m in range(h)]


def valuation(red, h, B):
    """v of sum_m red[m] t^m in Z[zeta_2h] with t = zeta: min over Pascal-transformed coefficients of (m + h v2(c_m))."""
    best = None
    for m in range(h):
        c = sum(red[i] * B[i][m] for i in range(m, h))
        if c:
            v = h * ((abs(c) & -abs(c)).bit_length() - 1) + m
            best = v if best is None else min(best, v)
    return best


def turns(red, h):
    r = 0
    a = list(red)
    if all(x == 0 for x in a):
        return None, None
    while all(x % 2 == 0 for x in a):
        a = [x // 2 for x in a]
        r += 1
    b = [x % 2 for x in a]
    while b and b[-1] == 0:
        b.pop()
    m = 0
    while True:
        if sum(b) % 2:
            return r, m
        q, c = [0] * (len(b) - 1), 0
        for i in range(len(b) - 1, 0, -1):
            q[i - 1] = b[i] ^ c
            c = q[i - 1]
        b, m = q, m + 1
        while b and b[-1] == 0:
            b.pop()
        if not b:
            return r, None


def run():
    t0 = time.time()
    # (1) at h = 16: moments and the imbalance vector against Cyc
    h = 16
    C = Cyc(h)
    rng = random.Random(1)
    for _ in range(5):
        T = sorted(rng.sample(range(2 * h), 7))
        E = records(T, h)
        for j in (2, 3, 4):
            direct = [0] * h
            for I in itertools.combinations(T, j):
                direct = C.add(direct, C.mono(sum(I)))
            red = reduce_fold(E[j], h)
            assert red == direct, (T, j)
            # the valuation from the folded Pascal transform equals Cyc.val of the direct element
            B16 = [[comb(i, k) for k in range(h)] for i in range(h)]
            assert valuation(red, h, B16) == C.val(direct), (T, j)
    # (2) conductor 128
    h = 64
    B = [[comb(i, j) for j in range(h)] for i in range(h)]
    hist = {}
    deep = []
    count = 0
    for w in range(1, 64):
        T = [a for a in range(64) if a not in (0, w)]
        E = records(T, h)
        for j in range(1, 62):
            red = reduce_fold(E[j], h)
            v = valuation(red, h, B)
            r, J = turns(red, h)
            assert v is not None and r is not None and v == h * r + J, (w, j, v, r, J)
            hist[r] = hist.get(r, 0) + 1
            count += 1
            if r >= 2:
                deep.append((w, j, v))
    assert count == 3843 and hist == {0: 3794, 1: 48, 2: 1} and deep == [(32, 31, 154)], (count, hist, deep)
    print(f"(1) moments and imbalance vectors agree with Cyc at h = 16; (2) conductor 128 defect census: {count} records, turns {hist}, two-turn record {deep} (5h/2 - 6 = {5 * h // 2 - 6})")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
