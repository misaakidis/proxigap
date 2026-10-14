"""o026sf -- the turn recursion in the frequency basis and the square as the carry: at level n = 8 2^k the certificate Psi lives in Z[t]/(t^n + 1)
(t = zeta_(2n), n = phi(2n)), its reduction R has the Z-basis t^i, i < n, equivalently the basis (t - 1)^m with distinct valuations m, so the
depth is exact with no ties: 8 d + 4 = n r + J_r, where 2^r is the content of R and J_r is the multiplicity of t = 1 in R / 2^r mod 2; the
second Witt digit of the level polynomial is the square, (t^n + 1 - (t + 1)^n) / 2 = t^(n/2) mod 2, so the only carry across a turn is the
raw digit rotated by a quarter turn, and an accident is the raw digit meeting its own rotated copy (places note section 3.5, framework
section 244).

Setting.  Level 64 (k = 3): Psi from o026ns.psi_poly reduced by t^(2n) = 1 and t^n = -1; d = depth of Q = (c - 2) P~ in c-units (o026sb.d_tower),
j = Lucas order of Q, J_raw = 8 j + 4 the Lucas multiplicity of t = 1 in the unreduced Psi mod 2.  Census: 30 random live chiral seven-sets
(seed 2026), the 64 resonant readings of o026rx, the loss set and the orbit (96 readings).

Claims.
  (1) [P] 8 d + 4 = n r + J_r on all 96 readings: the depth is the content of the reduced certificate plus the multiplicity of t = 1 of its
          primitive part mod 2.  Proof: the basis (t - 1)^m, m < n, has distinct valuations in a totally ramified extension of degree n, so the
          valuation of a combination is the minimum of m + n v2(coefficient); the content gives r turns and the first odd coefficient of the
          primitive part is at m = J_r.
  (2) [P] (t^n + 1 - (t + 1)^n) / 2 = sum_(0<i<n) (C(n, i)/2) t^i = t^(n/2) mod 2, since v2 C(n, i) = k' - v2(i) for n = 2^k' (Kummer) is 1 only
          at i = n/2.  [T] checked.
  (3) [T] one and two turns are exact: on every reading with J_raw < 3 n the depth is the Lucas order (79 readings, r <= 2); every reading
          at r = 3 deviates (17 readings), where the realised order J_3 is 4 when the raw order J_0 = J_raw - 3 n is 20, 28, 36 or 60 (losses) and
          is 20, 28 or 36 when J_0 = 4 (accidents): the raw digit at order 4 is replaced by its sum with a carry of order 4, and the sum's
          order is 4 + n/4, 4 + 3n/8 or 4 + n/2, the quarter turn, three eighths and the half turn, never more.
  (4) [D] mechanism: reducing by t^n + 1 = (t + 1)^n - 2 S with S = t^(n/2) mod 2 adds S q to the next digit, q the quotient, so the carry is
          the raw digit rotated by t^(n/2) = i, the square; raw + raw t^(n/2) = raw (1 + t^(n/2)) = raw (t - 1)^(n/2) mod 2 raises the order by
          exactly n/2, the half turn, and the smaller accidents are partial agreement of the rotated copy through the octagon's t^(n/4) terms.
          The ceiling a <= 1/2 is the statement that no other carry source supplies a half turn.  Not proved.
Runtime: about 1 min.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026ns_chebyshev_line import psi_poly  # noqa: E402
from o026rn_octave_ring import pmul, ptilde  # noqa: E402
from o026sb_orbit_formula import d_tower, live  # noqa: E402

n, k = 64, 3


def reduce_mod(coeffs):
    a = [0] * n
    for i, c in enumerate(coeffs):
        e = i % (2 * n)
        if e >= n:
            a[e - n] -= c
        else:
            a[e] += c
    return a


def ord1_mod2(a):
    b = [x % 2 for x in a]
    while b and b[-1] == 0:
        b.pop()
    if not b:
        return None
    m = 0
    while True:
        if sum(b) % 2:
            return m
        q, r = [0] * (len(b) - 1), 0
        for i in range(len(b) - 1, 0, -1):
            q[i - 1] = b[i] ^ r
            r = q[i - 1]
        b, m = q, m + 1
        while b and b[-1] == 0:
            b.pop()
        if not b:
            return None


def turns(ks):
    coeffs, _ = psi_poly(ks)
    a = reduce_mod(coeffs)
    Q = pmul([-2, 1], ptilde(ks))
    d = d_tower(Q, k)
    j = next(e for e, q in enumerate(Q) if q % 2)
    r = 0
    while all(x % 2 == 0 for x in a):
        a, r = [x // 2 for x in a], r + 1
    return d, j, r, ord1_mod2(a)


def run():
    t0 = time.time()
    rng = random.Random(2026)
    rows = []
    while len(rows) < 30:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, n):
            rows.append(ks)
    arc = [1, 17, 33, 49]
    for tp in (0, 1):
        for tq in (0, 2):
            p, q = 5 + 16 * tp, 9 + 16 * tq
            pts = [p, (p + 32) % 128, q]
            if len(set(x % 64 for x in arc + pts)) < 7:
                continue
            for bits in itertools.product((0, 1), repeat=4):
                ks = sorted(((x + 64 * b) if b else x) for x, b in zip(arc, bits)) + pts
                if live(ks, n):
                    rows.append(ks)
    rows += [[5, 9, 17, 37, 65, 97, 113], [1, 5, 9, 17, 33, 37, 49]]
    assert len(rows) == 96
    tab = {}
    for ks in rows:
        d, j, r, J = turns(ks)
        Jraw = 8 * j + 4
        assert 8 * d + 4 == n * r + J, (ks, d, j, r, J)  # (1)
        tab.setdefault(r, []).append((Jraw - r * n, J))
    assert all(J0 == J for r in (1, 2) for J0, J in tab[r]) and sum(len(tab[r]) for r in (1, 2)) == 79  # (3)
    acc = sorted(J for J0, J in tab[3] if J0 == 4)
    loss = sorted((J0, J) for J0, J in tab[3] if J0 != 4)
    assert len(tab[3]) == 17 and sorted(acc) == [20, 20, 20, 20, 28, 28, 36, 36] and all(J == 4 for J0, J in loss) and sorted(J0 for J0, J in loss) == [20, 20, 20, 20, 28, 28, 36, 60, 60], (acc, loss)
    assert set(tab) == {1, 2, 3}
    second = [i for i in range(1, n) if (comb(n, i) // 2) % 2]
    assert second == [n // 2]  # (2)
    print(f"96 readings: 8d+4 = n r + J_r on all; r <= 2 exact on 79; r = 3 on 17: accidents J_0 = 4 -> {sorted(set(acc))}, losses -> 4 from {sorted(set(J0 for J0, _ in loss))}; second digit of t^n+1 at {second}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
