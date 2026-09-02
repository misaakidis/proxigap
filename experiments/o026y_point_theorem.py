"""O026y -- THE SMALLEST ODD-ODD OBJECT: one even point plus an odd set is never phase  [P], and the deep-pair-record lemma  [P].

(1) POINT THEOREM.  An odd set B subset Z/N with e2(B) = 0 (mod 2) is a point.
    Proof (tower).  e2(B) = (E2'_B + b'b'', b'b'') with B = 2B' u (2B''+1); the sub-halves have opposite parity, so one sum is a unit and
    b'b'' = 0 forces the other to vanish, i.e. that sub-half is EMPTY (e1 is the indicator).  So B is a lift of an odd B' with e2(B') = 0
    (F is injective); descend to conductor 1.  QED
    Corollary.  S = {2p} u (2B+1) is phase iff e2(B) = e3(B) = 0 (the pincer with a = eta^p, gamma(a) = 0, e2(A) = 0), hence never for |B| >= 3:
    the (1, k) column of O026 §22 is < N at every conductor.
(2) DEEP-RECORD LEMMA.  For odd B:  v(e2(B)) >= N-3  <=>  the even-size sub-half is a class union mod 2 of Z/(N/2) (empty, evens, odds, all)
    and E2'_B = e2(B') + eta' e2(B'') is a constant (0 or the all-ones).   [w^{N-3}, w^{N-2}, w^{N-1} = (w'^{n'-2}, w'^{n'-2}), (1', 0), (0, 1')]
    At N = 16 exactly the 16 sets point ⊔ class satisfy it (exhaustive).
Run: python3 experiments/o026y_point_theorem.py   (~20 s)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth, superset_zeta
from collections import Counter
for N in (8, 16):
    assert not [m for m in range(1, 1 << N) if bin(m).count('1') % 2 == 1 and bin(m).count('1') > 1
                and not any(ek([j for j in range(N) if m >> j & 1], 2, N))]
print("(1) odd sets with e2 = 0 are points: exhaustive N = 8, 16")
N = 16; n = 8; C = Counter()
for m in range(1, 1 << N):
    if bin(m).count('1') % 2 == 0: continue
    B = [j for j in range(N) if m >> j & 1]; e2 = ek(B, 2, N); v = depth(e2, N) if any(e2) else N
    B1 = [b // 2 for b in B if b % 2 == 0]; B2 = [b // 2 for b in B if b % 2]
    ev = B2 if len(B1) % 2 else B1
    cu = set(ev) in (set(), set(range(0, n, 2)), set(range(1, n, 2)), set(range(n)))
    E2p = superset_zeta([x ^ y for x, y in zip(ek(B1, 2, n), [ek(B2, 2, n)[(i - 1) % n] for i in range(n)])], n)
    C[(v >= N - 3, cu and not any(E2p[:n - 1]))] += 1
assert C == Counter({(True, True): 16, (False, False): 32752}), C
print("(2) v(e2(B)) >= N-3  <=>  [even sub-half a class union mod 2, E2' constant]: exhaustive N = 16:", dict(C))
print("all assertions passed")
