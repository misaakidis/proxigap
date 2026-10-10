"""o026id -- the Vandermonde skeleton stays within one turn; the defect is not the tier ties; minors do not localise (framework section 88).

With D_5 = det[sum_k eta_k^i xi_k^j] = sum_S Vand(eta_S) Vand(xi_S) (o026ic) and its excess excess' = (v(D_5) - 40 - 2 E_min)/2:
Claims.
  (1) [T] at level 128, over 500 random seven-point class sets, excess' <= n - 16 (observed maximum 92 = n - 36 over 1500 in the scratch sweep),
          while the certificate's excess reaches n + 16 in the census: the unit-free skeleton never crosses the octave boundary; the crossing (content
          excess 1, section 82) is carried entirely by the units U_S of the five-point certificates.  At level 64 the deep tail (certificate excess 96 to
          112) has excess' = 44 = n - 20 in every case (o026ic).
  (2) [T] the defect delta = excess - excess' is not the tie phenomenon of the tier decomposition (peer section 79): at level 64 (120 seven-point
          samples) of the configurations with delta > 0 at most one has two tier sums tied at the minimal depth; most have no tie.
  (3) [T] the leading principal minors of the moment matrix do not localise the accident: the 1 x 1 minor is N (a unit), the 2 x 2 and 3 x 3 minors
          vary with the configuration, and the step from the 4 x 4 to the 5 x 5 minor is not a function of the excess (it takes several values at
          excess 16).
Runtime: about 3 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gx_committee_expansion import weight  # noqa: E402
from o026ic_cauchy_binet import D5, coords, det, energy, pw  # noqa: E402


def moment_matrix(C, ks):
    eta, xi = coords(C, ks)
    M = []
    for i in range(5):
        row = []
        for j in range(5):
            s = [0] * C.n
            for k in range(len(ks)):
                s = C.add(s, C.mul(pw(C, eta[k], i), pw(C, xi[k], j)))
            row.append(s)
        M.append(row)
    return M


def tie(C, ks):
    n, N = C.n, len(ks)
    terms = [(energy(S, n), C.mul(C.G(list(S)), weight(C, ks, S))) for S in itertools.combinations(ks, 5)]
    vals = []
    for E in sorted({e for e, _ in terms}):
        s = [0] * n
        for e, t in terms:
            if e == E:
                s = C.add(s, t)
        v = C.val(s)
        if v is not None:
            vals.append(v)
    return vals.count(min(vals)) >= 2


def claim_1():
    n = 128
    C = Cyc(n)
    rng = random.Random(1287)
    mx = -1
    done = 0
    while done < 500:
        ks = sorted(rng.sample(range(1, 256, 4), 7))
        if len({k % n for k in ks}) < 7:
            continue
        done += 1
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        mx = max(mx, (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2)
    assert mx <= n - 16, mx
    return mx


def claims_23():
    n = 64
    C = Cyc(n)
    rng = random.Random(7)
    tab = Counter()
    steps = Counter()
    done = 0
    while done < 120:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if len({k % n for k in ks}) < 7:
            continue
        done += 1
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        exc = C.val(C.G(ks)) - 28 - n - Emin
        M = moment_matrix(C, ks)
        assert M[0][0] == C.scal(7, C.mono(0))
        lead = [C.val(det(C, [row[:r] for row in M[:r]])) for r in range(1, 6)]
        excp = (lead[4] - 40 - 2 * Emin) // 2
        delta = exc - excp
        if delta > 0:
            tab[tie(C, ks)] += 1
        if exc == 16:
            steps[lead[4] - lead[3]] += 1
    assert tab[True] <= 1 and tab[False] >= 3, dict(tab)
    assert len(steps) >= 2, dict(steps)
    return dict(tab), dict(steps)


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) level 128, 500 class sets: maximal skeleton excess {claim_1()} <= n - 16 (certificate census maximum n + 16)")
    tab, steps = claims_23()
    print(f"(2) level 64: among delta > 0 cases, tie between tier sums: {tab}; (3) step from the 4x4 to the 5x5 minor at excess 16 takes values {steps}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
