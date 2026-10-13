"""o026rb -- the harmonic induction and the birth jets: the certificate of a configuration at a level is the Taylor expansion, along the bit
that separates its points, of the certificate of the degenerate configuration one harmonic down; the leading jet's order is set by the
coincidence structure through the restriction rule and the Vandermonde, and the orbit is born one order late because its three equal-cost
splits cancel (framework section 221).

Setting.  Level n = 64, exponents k_i; at harmonic q = 2^a write k_i = t_i + q h_i with t_i = k_i mod q (the configuration folded to level q/2,
lifted canonically) and h_i the quotient.  On the ray x_i = (1 + T)^(k_i) = (1 + T)^(t_i) (1 + u)^(h_i), u = (1 + T)^q - 1 = T^q mod 2, so
        g_k = sum_m u^m D^(m) g_t,   D^(m) the m-th Hasse derivative of g_t along x_i -> x_i (1 + eps)^(h_i)       [P, exact over Z].
Modulo 2 the lifted skeleton is sum_m T^(qm) D^(m) g_t-bar, and its order is min_m (q m + ord D^(m)) off ties.

Claims.
  (1) [P] the harmonic step identity; [T] modulo 2 to T^(7q) on the orbit (1, 5, 9, 17, 33, 37, 49) at q = 32 and on three random chiral 7-sets
          at q = 32 and q = 16 (jets of order 7).
  (2) [T] the birth law.  Where the folded configuration t has coincident points, g_t-bar vanishes (restriction rule Psi-bar(x, x, rest) =
          eta^4 Psi-bar(rest), and Psi-bar_3 = Psi-bar_1 = 0), and the leading jet m_0 is
              m_0 = min over a coincident pair {a, b} restricted for free of  sum over the remaining coincident pairs {c, d} of 2^v2(h_c - h_d),
          the Vandermonde orders of the five-point certificate along the separating field: exact on all seven (set, harmonic) cases,
          m_0 = 2 on the orbit and 2, 5, 0, 1, 0, 1 on the random sets, the leading jet being the first nonzero one.
  (3) [T] the position.  j0 = min_m (q m + ord D^(m)).  On the random sets consecutive jets lose at most the harmonic q in order, so the
          leading jet sets the position: 148 = 2 x 32 + 84 = 5 x 16 + 68, 92 = 92 = 16 + 76.  On the orbit the leading jet (m = 2) has order
          116 while the next has 68, a drop of 48 beyond the harmonic 32, so the THIRD jet sets the position, 164 = 3 x 32 + 68 against
          64 + 116 = 180: the orbit's seed anomaly is an anomalously deep leading birth jet (16 deeper than the tie value 100), not a
          cancellation.  Beyond it the jets lose one atom per derivative (68, 64, 60, 56).
Runtime: about 2 min (108 s).
"""
import random
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026qy_affine_in_lifts as qy  # noqa: E402
from o026nl_one_power_series import series  # noqa: E402

M = 300
ORDER = 7


def ord2(c):
    for j, x in enumerate(c):
        if x & 1:
            return j
    return None


def v2(x):
    return (x & -x).bit_length() - 1


def jets_h(t, h):
    qy.ORDER = ORDER
    J = qy.Jet(M)
    S = J.S
    N = len(t)
    eta, y = [], []
    for i, k in enumerate(t):
        xp, xm = S.mono(k), S.mono(-k)
        if h[i]:
            xpj = [S.scal(comb(h[i], d), xp) for d in range(ORDER)]
            xmj = [S.scal(qy.binom_series(S, -h[i], d), xm) for d in range(ORDER)]
        else:
            xpj, xmj = J.const(xp), J.const(xm)
        eta.append(J.add(xpj, xmj))
        y.append(J.sub(xpj, xmj))
    q1, q2 = qy.pell_jet(J, eta, 1)
    m1, m2 = qy.pell_jet(J, y, -1)
    W = J.sub(J.mul(J.add(q2, J.scal(N - 1, q1)), m1), J.mul(q1, J.sub(m2, J.scal(N - 1, m1))))
    return [[c // 2 for c in part] for part in W]


def predicted_m0(t, h):
    groups = defaultdict(list)
    for i, ti in enumerate(t):
        groups[ti].append(i)
    pairs = [(a, b) for g in groups.values() for a, b in combinations(g, 2)]
    if not pairs:
        return 0
    best = None
    for a, b in pairs:
        cost = sum(2 ** v2(h[c] - h[d]) for c, d in pairs if c not in (a, b) and d not in (a, b))
        best = cost if best is None else min(best, cost)
    return best


def analyse(ks, q):
    t = [k % q for k in ks]
    h = [k // q for k in ks]
    D = jets_h(t, h)
    orders = [ord2(d) for d in D]
    g = series(ks, M)
    g0 = [c & 1 for c in g]
    pred = [0] * M
    for m, d in enumerate(D):
        for j in range(q * m, M):
            pred[j] ^= d[j - q * m] & 1
    assert all(pred[j] == g0[j] for j in range(min(M, ORDER * q))), (ks, q)
    m_first = next(m for m, o in enumerate(orders) if o is not None)
    j0 = ord2(g)
    vals = [(q * m + o, m) for m, o in enumerate(orders) if o is not None]
    assert min(vals)[0] == j0 and sorted(vals)[1][0] > j0, (ks, q, orders, j0)
    m_pos = min(vals)[1]
    drops = [orders[m] - orders[m + 1] for m in range(m_first, ORDER - 1)]
    return m_first, m_pos, orders, j0, predicted_m0(t, h), drops


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    m_first, m_pos, orders, j0, pm, drops = analyse(base, 32)
    assert (m_first, m_pos, orders, j0, pm, drops) == (2, 3, [None, None, 116, 68, 64, 60, 56], 164, 2, [48, 4, 4, 4]), (m_first, m_pos, orders, j0, pm, drops)
    rng = random.Random(221)
    out = {}
    for ks in [sorted(rng.sample(range(1, 128, 4), 7)) for _ in range(3)]:
        for q in (32, 16):
            m_first, m_pos, orders, j0, pm, drops = analyse(ks, q)
            assert m_first == pm == m_pos and max(drops) <= q, (ks, q, m_first, pm, m_pos, orders, drops)
            out[(tuple(ks), q)] = (m_first, j0, orders)
    expected = {32: [(2, 148), (0, 92), (0, 92)], 16: [(5, 148), (1, 92), (1, 92)]}
    for q in (32, 16):
        assert [(v[0], v[1]) for k, v in out.items() if k[1] == q] == expected[q], out
    return out


if __name__ == "__main__":
    t0 = time.time()
    out = run()
    print("(1)-(3) harmonic step exact; orbit: leading jet m = 2 (order 116) as predicted, position set by the third (164 = 96 + 68); random births:")
    for k, v in out.items():
        print("   ", k, "m0 =", v[0], "j0 =", v[1], "jet orders", v[2])
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
