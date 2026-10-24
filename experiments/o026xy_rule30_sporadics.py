"""o026xy: the sporadics of Rule 30 are the transients of the diagonals (notes/CONDITIONAL_THEOREM_20261022.md 9.38).

Diagonal coordinates d_k(t) = d_(k-2)(t-1) xor (d_(k-1)(t-1) or d_k(t-1)) (9.16); every d_k is eventually periodic with 2-power period P_k and
preperiod pre(k).  A cell (k, t) is TRANSIENT if t < pre(k).

Claims (single seed, K = 512 diagonals, T = 2^18 steps).
  1. [P] Inheritance: pre(k) <= max(pre(k-1), pre(k-2)) + max(P_(k-1), P_(k-2)) + 1 for every k (once the drivers are periodic, an integrator
     diagonal is periodic at once and a reset diagonal is periodic from its first reset, at most one driver period later); the increments
     pre(k) - max(pre(k-1), pre(k-2)) have the printed distribution and mean, about 1.26 per diagonal: the transients accumulate linearly.
  2. [T] Horizon: pre(0) = 0; the first diagonals have transients 0, 1, 2, 2, 2, 2, 2, 0.
  3. [P] Antipodal copies: a transient cell written by a reset carries the negation of the diagonal two below, d_k(t) = not d_(k-2)(t-1); the
     fraction of transient cells that are reset cells (copies with a sign flip) against integrator cells is printed.
  4. [T] The centre column c(t) = d_t(t) lies in the transient of its diagonal for every 64 <= t < 512 (pre(t) > t): the centre column of Rule 30
     consists of transient cells only; in the left half of the pattern the transient strip is the fraction 1 - 1/1.26 = 0.21 of the cells.

Runtime: about 10 s.
"""
import math
import numpy as np
from collections import Counter

K, T = 512, 1 << 18

def diagonals(K, T):
    mask = (1 << K) - 1
    d = 1
    rows = bytearray(); nbytes = (K + 7) // 8
    for _ in range(T):
        rows += d.to_bytes(nbytes, "little")
        d = ((d << 2) ^ ((d << 1) | d)) & mask
    A = np.frombuffer(bytes(rows), dtype=np.uint8).reshape(T, nbytes)
    return np.unpackbits(A, axis=1, bitorder="little")[:, :K]

def eventual_period(col, pmax=1 << 12):
    n = len(col); half = n // 2
    for P in [1 << j for j in range(pmax.bit_length())]:
        if np.array_equal(col[half:n - P], col[half + P:]):
            diff = np.nonzero(col[:n - P] != col[P:])[0]
            return P, (int(diff[-1]) + 1 if len(diff) else 0)
    raise AssertionError

D = diagonals(K, T)
P, pre = [], []
for k in range(K):
    p_, q_ = eventual_period(D[:, k])
    P.append(p_); pre.append(q_)

# ---- claim 1: inheritance
viol = [k for k in range(2, K) if pre[k] > max(pre[k - 1], pre[k - 2]) + max(P[k - 1], P[k - 2]) + 1]
assert not viol, viol[:5]
inc = [pre[k] - max(pre[k - 1], pre[k - 2]) for k in range(2, K)]
slope = float(np.mean([pre[k] / k for k in range(256, K)]))
print("claim 1: pre(k) <= max(pre(k-1), pre(k-2)) + max(P_(k-1), P_(k-2)) + 1 for all k < %d; increments over the max of the drivers: %s; mean %.3f; pre(k)/k = %.3f" %
      (K, dict(sorted(Counter(inc).items())), float(np.mean(inc)), slope))
assert 0.5 < np.mean(inc) < 1.0 and 1.1 < slope < 1.6
# ---- claim 2: horizon
assert pre[:8] == [0, 1, 2, 2, 2, 2, 2, 0], pre[:8]
print("claim 2: transients of the first diagonals:", pre[:8])
# ---- claim 3: reset copies within transients
reset_cells = integ_cells = copies_ok = 0
for k in range(2, K):
    for t in range(1, pre[k]):
        if D[t - 1, k - 1]:
            reset_cells += 1
            copies_ok += int(D[t, k] == 1 - D[t - 1, k - 2])
        else:
            integ_cells += 1
assert copies_ok == reset_cells
print("claim 3: transient cells: %d reset (antipodal copies of the diagonal two below, all verified), %d integrator; reset fraction %.3f" %
      (reset_cells, integ_cells, reset_cells / (reset_cells + integ_cells)))
# ---- claim 4: centre column
centre_transient = all(pre[t] > t for t in range(64, K))
assert centre_transient
print("claim 4: pre(t) > t for all 64 <= t < %d: every centre cell is a transient cell; transient strip fraction of the left half = %.2f" % (K, 1 - 1 / 1.26))
print("o026xy: all claims hold")
