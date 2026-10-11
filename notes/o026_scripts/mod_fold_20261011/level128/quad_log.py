"""Two-pair top quads (offset a) with equality skeleton W - 4 in log coordinates e (class = 5^e mod n, e in Z/(n/4), Galois =
translation).  Normalise: pair P = {0, E/2}, pair Q = {t, t + E/2}, t = 2^(a-2) * odd chosen in [0, E/2) minimal over the swap of P, Q.
Report per orbit (t, singles e mod E) -> lift profile.  usage: python3 quad_log.py n a
"""
import itertools
import pickle
import sys
from collections import Counter, defaultdict

from lib import lift_profile, lifted, load

n, a = int(sys.argv[1]), int(sys.argv[2])
M = n.bit_length() - 1
E = n // 4
W = n // 2 + 2 ** a
lg = {pow(5, e, n): e for e in range(E)}
rows = [r for r in load(n) if r["a"] == a]
out = {}
for r in rows:
    cs = r["cs"]
    es = [lg[c] for c in cs]
    prs = [(x, y) for x, y in itertools.combinations(es, 2) if (x - y) % E == E // 2]
    best = None
    for p in prs:
        for base in p:
            sh = [(e - base) % E for e in es]
            q = [x for x in prs if x != p][0]
            t = min((q[0] - base) % (E // 2), (q[1] - base) % (E // 2))
            singles = tuple(sorted(e for e in sh if e % (E // 2) not in (0, t)))
            key = (t, singles)
            if best is None or key < best[0]:
                best = (key, base)
    (t, singles), base = best
    mult = pow(5, (-base) % E, 2 * n)
    img = {}
    for L in range(128):
        ks = [(mult * k) % (2 * n) for k in lifted(cs, L, n)]
        order = sorted(range(7), key=lambda i: ks[i] % n)
        cs2 = tuple(ks[i] % n for i in order)
        L2 = sum((ks[i] >= n) << j for j, i in enumerate(order))
        img[L2] = r["fe"][L]
    prof = lift_profile(cs2, img, r["sk"], n)
    out[(t, singles)] = (r["sk"], prof, cs2)

pickle.dump(out, open(f"quad_log{n}_{a}.pkl", "wb"))
cnt = Counter((v[0], v[1][0], v[1][1:]) for v in out.values())
for k in sorted(cnt, key=str):
    print(k, cnt[k])
print("equality orbits (skeleton W - 4):")
for (t, sg), (sk, prof, cs2) in sorted(out.items()):
    if sk == W - 4:
        print("  t =", t, "singles", sg, "mod E/2:", tuple(sorted(e % (E // 2) for e in sg)), "->", prof)
