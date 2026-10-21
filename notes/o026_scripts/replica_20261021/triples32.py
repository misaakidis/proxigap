import numpy as np, math, json, sys
from collections import Counter
exec(open('saddles32.py').read().split("tests = [97")[0])
tests = [97, 193, 257, 353]; Ep = {p: esym_mod(Tidx, p, t) for p in tests}
for (p1, p2) in [(7, 9), (6, 9), (5, 9)]:
    idx = [t - p1, t - p2]
    k0 = Counter(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx])); S2 = sum(c*c for c in k0.values()); S3 = sum(c**3 for c in k0.values())
    for p in tests:
        P = p ** 2; kp = Counter(zip(*[Ep[p][m] for m in idx]))
        E3 = sum(c ** 3 for c in kp.values()); E3p = S3 + 3 * (S2 * X - S3) / P + (X ** 3 - 3 * S2 * X + 2 * S3) / P ** 2
        # connected triple part: E3 - [diagonal + pair terms] against its random value
        E2 = sum(c * c for c in kp.values())
        trip = E3 - 3 * E2 + 2 * X; tripp = (X ** 3 - 3 * S2 * X + 2 * S3) / P ** 2
        print(json.dumps(dict(line=(p1, p2), p=p, E3=E3, E3_pred=round(E3p), triples_distinct=trip, pred=round(tripp, 1), ratio=round(trip / tripp, 4))))
        sys.stdout.flush()
