"""Smallest negative-slack sub-configuration of the negative-slack pencils of section 16 (scroll note, section 32).

N = 16, k = 8, t = 5, smooth domain, the same 1500 forced-5 pencils per prime as o026zg_bilinear_count.py.  For each
pencil with negative slack, the least m >= 3 such that some m of its challenges form a sub-configuration of negative
slack (sub-configurations that are a single line or two points are excluded: the gauge count does not apply to them).
Claims asserted:
  [T] p = 97: 90 pencils; the smallest negative sub-configuration is the whole configuration in 48 and a proper one
      in 42; its size is 4 in 5 pencils, 5 in 11, 6 in 51, 7 in 23; never 3.
  [T] p = 193: 15 pencils; whole configuration in 9, proper in 6; sizes 4, 5, 6, 7 in 2, 3, 7, 3 pencils.
Runtime: about 10 seconds.
"""
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zg_bilinear_count.py")
import itertools, sys, numpy as np
from collections import Counter
src = open(HERE).read().replace("__file__", repr(HERE))
src = src.replace("    return M, sigma, r, (sigma + 2 * r - 2) * k + M - 4 - cross, info\n", "    return M, sigma, r, (sigma + 2 * r - 2) * k + M - 4 - cross, (zs, chal)\n")
src = src[:src.index('if __name__')]
g = {}; exec(src, g); N, k, t, w, c = g["N"], g["k"], g["t"], g["w"], g["c"]
def slack_sub(sub, zs, chal, p):
    left = set(sub); blocks = []
    def line_class(i, j):
        zi, zj = zs[i], zs[j]; inv = pow(zi - zj, -1, p)
        V = [(chal[zi][0][e] - chal[zj][0][e]) * inv % p for e in range(k)]; P0 = [(chal[zi][0][e] - zi * V[e]) % p for e in range(k)]
        return frozenset(l for l in left if all((P0[e] + zs[l] * V[e] - chal[zs[l]][0][e]) % p == 0 for e in range(k)))
    while True:
        best = max((line_class(i, j) for i, j in itertools.combinations(sorted(left), 2)), key=len, default=frozenset())
        if len(best) < 3: break
        blocks.append(best); left -= best
    if len(left) + 2 * len(blocks) < 3: return 0          # a single line or two points: the gauge count does not apply
    cross = 0
    for x in range(N):
        d = sum(1 for l in left if x in chal[zs[l]][1]) + sum(min(2, sum(1 for l in B if x in chal[zs[l]][1])) for B in blocks)
        cross += max(0, d - 2)
    return (len(left) + 2 * len(blocks) - 2) * k + len(sub) - 4 - cross
Ts = list(itertools.combinations(range(N), t)); out = {}
for p in (97, 193):
    gg = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(gg, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; At = g["build"](X, p, t); rng = np.random.default_rng(3); res = Counter(); negs = 0
    for _ in range(1500):
        idx = rng.choice(len(At), 5, replace=False); zf = rng.choice(p, 5, replace=False)
        Mx = np.concatenate([np.concatenate([At[n], (int(z) * At[n]) % p], axis=1) for n, z in zip(idx, zf)])
        vv, rk = g["nullvec"](Mx, p); a = np.array(vv[:w], dtype=np.int64); b = np.array(vv[w:], dtype=np.int64)
        if rk < 15 or not a.any() or not b.any() or g["proportional"](a, b, p): continue
        M, sigma, r, slack, (zs, chal) = g["analyse"](X, At, Ts, a, b, p)
        if slack >= 0: continue
        negs += 1; core = M
        for m in range(3, M):
            if any(slack_sub(sub, zs, chal, p) < 0 for sub in itertools.combinations(range(M), m)): core = m; break
        res[(M, core)] += 1
    out[p] = (negs, Counter(co for (M, co), v in res.items() for _ in range(v)), sum(v for (M, co), v in res.items() if co < M))
    proper = sum(v for (M, co), v in res.items() if co < M)
    print(f"p={p}: {negs} negative-slack pencils; (M, smallest negative sub-configuration) -> count {dict(sorted(res.items()))}; proper core in {proper}", flush=True)
assert out[97][0] == 90 and dict(out[97][1]) == {4: 5, 5: 11, 6: 51, 7: 23} and out[97][2] == 42
assert out[193][0] == 15 and dict(out[193][1]) == {4: 2, 5: 3, 6: 7, 7: 3} and out[193][2] == 6
print("PASS")
