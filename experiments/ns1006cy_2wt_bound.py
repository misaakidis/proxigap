r"""A 2WT-type incidence bound, and bits x window.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 136.
  L1  projection lemma: phi(v)_j = v_j - x v_(j-1) kills tone(x) and sends tone(y) to (y - x) * tone'(y): the game (n, N, t) seen from the vertex x is the game
      (n - 1, N - 1, t - 1) at the SAME rung on the points other than x.  For a line l and a vertex x, the bad gamma of l having a certificate through x are exactly the
      bad gamma of phi(l) with a certificate avoiding x                                                             [(16, 8), a = 3: structured and random lines, every x]
  L2  hence  t * #bad(l) <= sum_x #bad_x(l) <= n * V(n-1, N-1, t-1),  and by induction down to the point-spectrum regime (t + 1 <= a: at most t + 1):
            #bad <= a * C(n, s) / C(t, s),   s = t + 1 - a      (s = 1 is the spectral-curve bound n of section 64; valid for every evaluation set)
      checked against every extremal line of the toy games of sections 115 and 132
  L3  bits x window: (a - 1) * log2 #bad <= n on the same lines; at the prize (a - 1) * A / n = 0.991; the proved bound there is ~ 5 * 10^5 bits, the conjectured one 128
"""
import sys, itertools, random, math, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom, nullspace
from ns1006cu_toy_game_16_8 import line_of, bad_points
def L1():
    n, k, p, a = 16, 8, 1179649, 3; N = n - k
    D = Dom(n, p, k, a); Dq = Dom(n, p, k + 1, a); assert Dq.pts == D.pts and Dq.t == D.t - 1
    rng = random.Random(8); lines = []
    F = [(0, 1, 8, 10, 12, 15), (0, 3, 6, 10, 11, 13), (1, 4, 6, 9, 13, 14)]; lines.append(line_of(F, D.pts, p))
    for _ in range(3):
        while True:
            ns = line_of([tuple(sorted(rng.sample(range(n), 6))) for _ in range(3)], D.pts, p)
            if len(ns) == 2: lines.append(ns); break
    cnt = 0
    for u, w in lines:
        bp, ca = bad_points(D, u, w)
        for x in range(n):
            X = D.pts[x]; up = {g for g, L in bp.items() if any(x in T for T in L)}
            phi = lambda v: [(v[j] - X * v[j - 1]) % p for j in range(1, N)]
            bq, caq = bad_points(Dq, phi(u), phi(w))
            down = {g for g, L in bq.items() if any(x not in T for T in L)}
            assert up == down, (x, sorted(map(str, up)), sorted(map(str, down))); cnt += 1
    print(f"PASS L1  projection from a vertex: bad gamma through x  =  bad gamma of the projected line avoiding x   ({cnt} (line, vertex) pairs at (16,8), a = 3)")
def L23():
    rows = [((8, 4, 2), 6), ((16, 8, 7), 2), ((16, 8, 6), 3), ((16, 8, 5), 4), ((16, 8, 4), 10), ((16, 8, 3), 24), ((16, 8, 2), 206)]
    out = []
    for (n, N, a), found in rows:
        t = N - a; s = max(0, t + 1 - a); B = (t + 1) if s == 0 else a * math.comb(n, s) / math.comb(t, s)
        assert found <= B and (a - 1) * math.log2(found) <= n
        out.append(f"(n,N,a)=({n},{N},{a}): found {found} <= {B:.0f}; (a-1)log2 = {(a-1)*math.log2(found):.1f} <= {n}")
    print("PASS L2/L3  " + ";  ".join(out))
    n = 1 << 20; N = n // 2; a = 8193; t = N - a; s = t + 1 - a; A = 126.857
    lg = lambda m, r: (math.lgamma(m + 1) - math.lgamma(r + 1) - math.lgamma(m - r + 1)) / math.log(2)
    proved = math.log2(a) + lg(n, s) - lg(t, s); m8 = lg(n, t)
    assert abs((a - 1) * A / n - 0.991) < 1e-3 and proved < m8
    print(f"PASS L3  the prize: (a-1) * A / n = {(a-1)*A/n:.4f};  log2 of the proved bound = {proved:.0f} bits (large-field bound M8: {m8:.0f}; saving {m8 - proved:.0f} bits = log2 C(n-s, a-1)/a);  bits x window: 128")
if __name__ == "__main__":
    L1(); L23()
