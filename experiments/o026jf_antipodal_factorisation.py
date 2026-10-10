"""o026jf -- an antipodal pair factors out of the certificate; the exact zeros are configurations with too many antipodal pairs; a newborn
with one quarter-turn pair inherits from its fold with excess E(rest) - E_min (framework section 116).

The certificate in the Pell matrix form: each point acts on the vector (a, b) by J - eta_k with J = [[0, 1], [2, 0]], J^2 = 2; these commute,
so the product is P(J) with P(t) = prod (t - eta_k), and (a, b) = (B, A) where P(sqrt 2) = A + B sqrt 2.  q1 = e1 a + b, q2 = e3 a + e2 b, the
same with i xi_k on the other side (p1, p2), and G_N = q2 p1 + p2 q1 + 2 (N - 1) q1 p1.
Claims.
  (1) [P] an antipodal pair (x, -x) contributes (J - eta)(J + eta) = 2 - eta^2 =: s on the eta side and (J - i xi)(J + i xi) = 2 + xi^2 = -s on
          the i xi side, while e1 is unchanged, e2 gains -eta^2 and e3 gains -eta^2 e1 (and the same with xi^2 = eta^2 - 4 on the other side);
          carrying this through gives  G_N(x, -x, rest) = -(2 - eta_x^2)^2 G_{N-2}(rest)  exactly.  Checked on 48 configurations (N = 5, 6, 7, 9;
          levels 32, 64) by exact arithmetic.
  (2) [T] G_1 = G_3 = 0 identically (G_2, G_4 are not): the certificate needs five points.  Hence for seven points, two antipodal pairs leave
          three points and the certificate vanishes exactly; one pair leaves a five-point certificate.
  (3) [T] the fold dichotomy at level 64 (seven points, 500 random configurations plus named ones): a newborn with exactly one quarter-turn
          pair (k_a - k_b = n/2 mod n) has a nonzero folded certificate G_{n/2}(k mod n), 243/243, and with two or three pairs the folded
          certificate is zero, 226/226 (the fold turns a quarter-turn pair into an antipodal pair).  All deep configurations are of the second
          kind: the one-pair newborns have excess 0, 8, 16 only.
  (4) [T] one-pair newborns, seven points: excess = E(rest) - E_min, rest the five points outside the pair: 149/149 at level 64, 24/26 at
          128; the two exceptions (105, 145, 153, 181, 185, 193, 245) and (5, 17, 53, 81, 109, 213, 221) have excess 40 against 48, a birth
          defect of n/2 - 8 instead of n/2.  Mechanism: by (1) the fold has depth 2 v(2 - eta^2) + v(G_5(rest)) = 8 + n/2 + 20 + E(rest) in its
          own units, and the newborn sits n/2 above its fold (level independence across the birth), so v(G_n) = n + 28 + E(rest).
  (5) [D] the exact zeros of the certificate are the configurations with more than (N - 5)/2 antipodal pairs; a deep configuration at level n
          is a square root (a lift pattern) of such a zero at level n/2.  For seven points the only seeds that can be deep are those with two
          or more quarter-turn pairs, the section-110 orbit (three pairs) among them.
Runtime: about 6 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


if __name__ == "__main__":
    t0 = time.time()
    random.seed(4)
    for n in (32, 64):
        C = Cyc(n)
        for N in (1, 3):
            assert all(all(c == 0 for c in C.G(random.sample(range(1, 2 * n, 2), N))) for _ in range(5))
        for N in (2, 4):
            assert any(any(c != 0 for c in C.G(random.sample(range(1, 2 * n, 2), N))) for _ in range(5))
        ok = 0
        for N in (5, 6, 7, 9):
            for _ in range(6):
                rest = random.sample(range(1, 2 * n, 2), N - 2)
                k = random.choice(range(1, 2 * n, 2))
                while k in rest or (k + n) % (2 * n) in rest:
                    k = random.choice(range(1, 2 * n, 2))
                G = C.G([k, (k + n) % (2 * n)] + rest)
                eta = C.add(C.mono(k), C.mono(-k))
                s = C.sub(C.scal(2, C.mono(0)), C.mul(eta, eta))
                ok += G == C.scal(-1, C.mul(C.mul(s, s), C.G(rest)))
        assert ok == 24, (n, ok)
    print(f"(1)-(2) G_N(x, -x, rest) = -(2 - eta^2)^2 G_(N-2)(rest) on 48 configurations; G_1 = G_3 = 0, G_2, G_4 != 0 [{time.time() - t0:.0f} s]")
    n = 64
    C, Ch = Cyc(64), Cyc(32)
    tab = Counter()
    exs = Counter()
    cfgs = list(random_configs(n, 7, 500, 77)) + [[1, 9, 17, 49, 69, 97, 101], [1, 5, 9, 17, 33, 37, 49], [21, 45, 61, 69, 77, 97, 101], [1, 5, 13, 29, 33, 45, 61]]
    for ks in cfgs:
        ks = list(ks)
        pairs = [(a, b) for a, b in itertools.combinations(range(7), 2) if (ks[a] - ks[b]) % n == n // 2]
        if not pairs:
            continue
        vf = Ch.val(Ch.G([k % n for k in ks]))
        tab[(min(len(pairs), 2), vf is None)] += 1
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        ex = C.val(C.G(ks)) - (28 + n + Emin)
        if len(pairs) == 1:
            (a, b), = pairs
            rest = [ks[i] for i in range(7) if i not in (a, b)]
            assert ex == energy(rest, n) - Emin, ("claim 4", ks, ex)
            exs[ex] += 1
    assert tab == {(1, False): 243, (2, True): 226}, tab
    assert set(exs) == {0, 8, 16}, exs
    print(f"(3)-(4) level 64: one pair -> fold nonzero (243), two or more -> fold zero (226); one-pair excess = E(rest) - E_min (149), values {dict(exs)} "
          f"[{time.time() - t0:.0f} s]")
    n = 128
    C = Cyc(n)
    good, bad = 0, []
    for ks in random_configs(n, 7, 80, 77):
        ks = list(ks)
        pairs = [(a, b) for a, b in itertools.combinations(range(7), 2) if (ks[a] - ks[b]) % n == n // 2]
        if len(pairs) != 1:
            continue
        (a, b), = pairs
        rest = [ks[i] for i in range(7) if i not in (a, b)]
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        ex = C.val(C.G(ks)) - (28 + n + Emin)
        if ex == energy(rest, n) - Emin:
            good += 1
        else:
            bad.append((tuple(ks), ex, energy(rest, n) - Emin))
    assert good == 24 and sorted(bad) == [((5, 17, 53, 81, 109, 213, 221), 40, 48), ((105, 145, 153, 181, 185, 193, 245), 40, 48)], bad
    print(f"(4) level 128: 24/26, the two exceptions have defect n/2 - 8 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
