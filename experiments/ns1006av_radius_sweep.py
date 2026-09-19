"""Sweep the radius from unique decoding to capacity on a small split prime, and watch what the piercing sets are and how they fold.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 56.   n = 16, k = 8 (N = 8 syndromes), p = 97 = 1 mod 16;  t = 1..7, a = N - t = 7..1  (capacity is t = 8, a = 0).
For each rung:  (i) random lines: mean number of piercing sets against the geometric-series prediction C(n,t)(p-1)/(p^a-1), and the mean number of bad gamma;
(ii) monomial lines (u, w) = (e_i, e_j): the maximum of bad gamma and of piercing sets;
(iii) the piercing sets as polygons: number of antipodal pairs they contain (pairs = the part that survives the fold; |T^2| = t - pairs), against all t-subsets."""
import sys, itertools, random, collections, math
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k, p = 16, 8, 97; N = n - k; h = n // 2
def pairs(T): return sum(1 for x in T if x < h and (x + h) in T)
if __name__ == "__main__":
    rng = random.Random(5)
    print(f"n={n} k={k} p={p}:  columns:  t  a  delta | random lines: mean #T (prediction)  mean #bad gamma | monomial lines: max #bad gamma, max #T | mean antipodal pairs in T: all sets / random-line piercers / best monomial line | pair-free share of piercers on the best monomial line")
    for a in range(7, 0, -1):
        D = Dom(n, p, k, a); t = D.t; Ts = D.Ts
        base = np.array([pairs(set(T)) for T in Ts]); pred = math.comb(n, t) * (p - 1) / (p ** a - 1)
        cntT = []; cntG = []; pr = []
        for _ in range(150):
            u = [rng.randrange(p) for _ in range(N)]; w = [rng.randrange(p) for _ in range(N)]
            g, idx, ca = D.cert(u, w, detail=True); cntT.append(len(idx)); cntG.append(len(set(g.tolist()))); pr += base[idx].tolist()
        best = (-1, -1, None)
        for i, j in itertools.combinations(range(N), 2):
            u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1
            g, idx, ca = D.cert(u, w, detail=True); G = len(set(g.tolist()))
            if (G, len(idx)) > best[:2]: best = (G, len(idx), (i, j, idx))
        i, j, idx = best[2]; bp = base[idx]
        print(f"  t={t} a={a} delta={t/n:.3f} | {np.mean(cntT):9.2f} ({pred:9.2f})  {np.mean(cntG):6.2f} | {best[0]:3d} {best[1]:6d}  (u,w)=(e{i},e{j}) |"
              f" {base.mean():.2f} / {np.mean(pr) if pr else float('nan'):.2f} / {bp.mean() if len(bp) else float('nan'):.2f} | {np.mean(bp == 0) if len(bp) else float('nan'):.2f}  (all sets: {np.mean(base == 0):.2f})")
