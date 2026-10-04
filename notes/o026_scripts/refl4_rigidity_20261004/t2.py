import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import *
import random
rng = random.Random(2)
# v(R5) at an exactly antipodal configuration (s, -s, f1, f2, f3):  dual coefficient = -(w_i) * A,  A = prod_f (y_f^2 - y_i^2) prod (y_fa + y_fb) R5
# and at a double wall (s,-s,j,-j,f): coefficient = w_i w_j * [8 pair factors] * R5  (up to sign)
for m in (8, 16, 32, 64, 128):
    labels = list(range(1, 2 * m, 4)); res1 = Counter(); res2 = Counter()
    for _ in range(40):
        ks = [rng.choice(labels) for _ in range(5)]
        i, l, f1, f2, f3 = range(5)
        # one antipode: points (k0,+),(k0,-),(k2,+),(k3,+),(k4,+); need no collision among the 4 distinct classes
        ok = all((ks[a] - ks[b]) % (2 * m) != m for a in (0, 2, 3, 4) for b in (0, 2, 3, 4) if a < b)
        if ok:
            pts = [(ks[0], 1), (ks[0], -1), (ks[2], 1), (ks[3], 1), (ks[4], 1)]
            D = wall_coefficient(pts, [1]); vD = val_rung(D, m)
            pred = 2 + vA_first(ks, m, 0, [2, 3, 4])          # v(w_i) + v(A)/R5
            res1[None if vD is None else vD - pred] += 1
        ok2 = all((ks[a] - ks[b]) % (2 * m) != m for a in (0, 2, 4) for b in (0, 2, 4) if a < b)
        if ok2:
            pts = [(ks[0], 1), (ks[0], -1), (ks[2], 1), (ks[2], -1), (ks[4], 1)]
            D = wall_coefficient(pts, [1, 3]); vD = val_rung(D, m)
            pred = 4 + vA_second(ks, m, 0, 2, 4)
            res2[None if vD is None else vD - pred] += 1
    print(f"rung {m}: v(R5) one antipode {dict(res1)} | double wall {dict(res2)}")
