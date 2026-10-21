#!/usr/bin/env python3
"""
o026wf — the joint induction for the middle window: the real-phase class is the completed zero set one level down, the mode lemma
(conjecture, with data), and the conditional bound on the sporadic 4-singles layer (round note §222).

Runtime: about 15 s.  numpy.

Setting.  Middle window e_j, j = t/2, t = N/2 - 2, on t-subsets of mu_N, N = 2^m.  A bulk is a set U ⊂ mu_M (M = N/2) of odd size 2k + 1 with
middle coefficient u = e_k(U); its phase is u/conj(u) (unimodular at every embedding) modulo roots of unity.

Claims.
(1) [P]+[T] The real-phase class is the completed zero set.  By the completion criterion (§212(d)), u/conj(u) is a root of unity iff U ∪ {x}
    is a zero of e_{k+1} for the completing point x (or u = 0 with e_{k+1}(U) = 0, a degenerate bulk).  So the real-phase bulks are the
    zeros of the window on (2k+2)-sets at level M with a point removed, less the degenerate bulks: at level 16, 1 824 = 392·6 - 48·11.
(2) [C] Mode lemma: for every phase class theta, #{U : phase(U) = theta} <= M^{O(1)}·#{U : phase real}.
    [T] level 16 (|U| = 5, exhaustive): real 1 824; the 2 496 other bulks fall into 46 classes, of sizes 16·{1, 2, 6, 11}; largest 176.
    [M] level 32 (|U| = 13, 20 000 sampled): real 408; the largest other class appears 15 times in the sample.
(3) [P] Conditional count.  For the 4-singles layer at level N (§217): each zero is a defect S (an antipodal-free 4-set) and a bulk U at level
    N/2 whose phase class equals that of e_1(S) (the zero fixes the root of unity).  So the non-torsion 4-singles zeros number at most
    #S · max_theta #{U : phase(U) = theta}, and under the mode lemma at most #S · M^{O(1)} · (t'·|Z_{N/2}|): a polynomial times the zero set one
    level down.  Checked at N = 32: 5 376 <= 29 120 · 176.

The prize is not proved.
"""
import itertools
import random
from collections import Counter

import numpy as np


def phase_classes(n, q, k, samples=None, seed=1):
    ks = np.arange(1, n, 2)
    z = np.exp(2j * np.pi / n)
    if samples is None:
        it = itertools.combinations(range(n), q)
    else:
        rng = random.Random(seed)
        it = (tuple(sorted(rng.sample(range(n), q))) for _ in range(samples))
    real, deg, fib = 0, 0, Counter()
    for U in it:
        E = np.zeros((k + 1, len(ks)), complex)
        E[0] = 1
        for a in U:
            x = z ** (ks * a)
            for i in range(k, 0, -1):
                E[i] = E[i] + E[i - 1] * x
        u = E[k]
        if np.abs(u).min() < 1e-9:
            deg += 1
            continue
        r = u / np.conj(u)
        if np.allclose(r ** (2 * n), 1, atol=1e-7):
            real += 1
            continue
        a0 = np.angle(r[0]) % (2 * np.pi / (2 * n))
        m = round((a0 - np.angle(r[0])) / (2 * np.pi / (2 * n))) % (2 * n)
        rr = r * np.exp(2j * np.pi * m * ks / (2 * n))
        fib[tuple(np.round(np.angle(rr), 6))] += 1
    return real, deg, fib


def zeros16():
    z = np.exp(2j * np.pi / 16)
    out = 0
    for T in itertools.combinations(range(16), 6):
        c = np.array([1.0 + 0j])
        for a in T:
            c = np.convolve(c, [1, z ** a])
        out += abs(c[3]) < 1e-8
    return out


def main():
    real, deg, fib = phase_classes(16, 5, 2)
    z16 = zeros16()
    assert z16 == 392 and deg == 48 and real == 1824 == 392 * 6 - 48 * 11, (z16, deg, real)
    sizes = sorted(Counter(fib.values()).items())
    assert len(fib) == 46 and sizes == [(16, 16), (32, 20), (96, 2), (176, 8)] and sum(fib.values()) == 2496, sizes
    print("(1)+(2) level 16: real-phase bulks %d = 392·6 - 48·11; other bulks %d in %d classes, sizes %s; largest %d"
          % (real, sum(fib.values()), len(fib), sizes, max(fib.values())))
    real32, deg32, fib32 = phase_classes(32, 13, 6, samples=20000)
    assert real32 == 408 and max(fib32.values()) == 15, (real32, max(fib32.values()))
    print("(2) level 32, 20000 sampled bulks: real %d; largest other class appears %d times" % (real32, max(fib32.values())))
    S = 29120
    assert 5376 <= S * max(fib.values())
    print("(3) N = 32: non-torsion 4-singles zeros 5376 <= #S · max class = %d" % (S * max(fib.values())))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
