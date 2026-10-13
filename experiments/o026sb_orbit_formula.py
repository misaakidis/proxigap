"""o026sb -- the orbit formula: the depth of the real certificate Q = Psi / y_2 at level 8 2^k is the 2-adic valuation of its norm, the
resultant of the level polynomial phi^k(c) with Q, and the resultant factors over the zeros of Q:
        d_n(Q) = v2 Res(phi^k, Q) = sum over zeros rho of Q of v2(phi^k(rho)) + 2^k v2(lead Q).
So the whole chain of levels is the 2-adic dynamics of one quadratic map, the fold phi(c) = c^2 - 2, on the zero set of one fixed polynomial:
the hole 0 is the critical point, the torsion points c_n are its backward orbit, a zero whose iterate has settled near the fixed point 2
contributes exactly one side, an unsettled zero contributes a fraction, a zero whose k-th iterate passes near the hole contributes one side
plus an excess and is settled by the next fold; the Lucas order is the number of zeros inside the open unit disk and the ceiling is an
exclusion radius 2^(-3/2) around the critical point for every iterate of every zero (framework section 241).

Claims.
  (1) [P] d_n(Q) = v2 N(Q(c_n)) = v2 Res(phi^k, Q) = sum_rho v2(phi^k(rho)) + 2^k v2(lead Q): the first equality because N(c_n) = +-2 makes
          v2 of the norm the c-adic valuation, the second because phi^k is the minimal polynomial of c_n, the third the product formula for
          resultants.  [T] the norm computed as the determinant of multiplication by Q on Z[c]/(phi^k) (Bareiss): v2(norm) = depth on the
          four orbit lifts at 64 and 128 and on six random live sets at 64.
  (2) [P] settling: if v2(x) > 1/2 then v2(x^2 - 2) = 1 exactly; if v2(x) < 1/2 then v2(x^2 - 2) = 2 v2(x).  Hence a zero at the shell of
          level 8 2^m contributes 2^(k-m) sides at level 8 2^k for k < m (a loss, doubling each level), 1 + a at k = m if it passes within
          2^(-1-a) of the hole, and exactly 1 at every level above: an accident is confined to one level and the Lucas order is the number of
          zeros in the open unit disk.
  (3) [T] the odd part of the norm is small on these sets: 9 to 14 bits at level 64, 45 to 64 at 128, so these configurations are
          Liouville-clean at every prime above 2^64 at level 128.
  (4) [C] the exclusion radius: v2(phi^k(rho)) <= 3/2 for every zero rho of every live configuration's certificate and every k, i.e. no
          iterate of a certificate zero lands within 2^(-3/2) of the critical point; this is the per-zero law a <= 1/2 of section 233.
Runtime: about 1 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, phi_iter, pmod, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def det_int(M):
    n = len(M)
    M = [row[:] for row in M]
    prev, sign = 1, 1
    for i in range(n):
        if M[i][i] == 0:
            sw = next((r for r in range(i + 1, n) if M[r][i] != 0), None)
            if sw is None:
                return 0
            M[i], M[sw] = M[sw], M[i]
            sign = -sign
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                M[r][c] = (M[r][c] * M[i][i] - M[r][i] * M[i][c]) // prev
        prev = M[i][i]
    return sign * M[n - 1][n - 1]


def norm(Q, k):
    F, m = phi_iter(k), 2 ** k
    Qr = pmod(Q, F)
    Qr = Qr + [0] * (m - len(Qr))
    rows = []
    for r in range(m):
        col = pmod([0] * r + Qr, F)
        col = col + [0] * (m - len(col))
        rows.append(col[:m])
    return det_int([[rows[r][c] for r in range(m)] for c in range(m)])


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    sets = [(base[:3] + lift, (3, 4)) for lift in ([17, 33, 37, 49], [17, 33, 37, 113], [17, 97, 37, 49], [81, 33, 37, 49])]
    rng = random.Random(241)
    while len(sets) < 10:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, 64):
            sets.append((ks, (3,)))
    odd_bits = {}
    for ks, ks_levels in sets:
        Q = pmul([-2, 1], ptilde(ks))
        for k in ks_levels:
            N = norm(Q, k)
            d = d_tower(Q, k)
            assert N != 0 and v2(abs(N)) == d, (ks, k, d, v2(abs(N)))
            odd_bits[(tuple(ks), k)] = (abs(N) >> d).bit_length()
    # (2) settling, as a check on random 2-adic-like integers: v2(x^2 - 2) = 1 when v2(x) >= 1
    for x in (2, 4, 6, 10, 2 ** 5 * 3):
        assert v2(x * x - 2) == 1
    ob = [v for (ks, k), v in odd_bits.items()]
    return len(odd_bits), odd_bits


if __name__ == "__main__":
    t0 = time.time()
    n, ob = run()
    print(f"(1) v2(norm) = depth on {n} readings; (3) bits of the odd part of the norm: {list(ob.values())}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
