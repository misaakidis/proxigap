"""Slices with two free roots.  For a line l and a fixed core S, the chords {y,z} with S u {y,z} piercing l lie on a curve of bidegree (2,2).
Claim tested here (t = 3, a = 2, core = one point x, all 4580 small integer lines, exact over Q-bar, n = 32 and 64):
the number of such chords is either small (the 2-power Beukers-Smyth bound: <= 14 * Area = 56 ordered points, i.e. <= 28 chords)
or the slice contains a torsion coset and the count grows with n."""
import sys, itertools, collections, numpy as np
sys.path.insert(0, 'experiments')
from ns1006w_integer_lines import mvec, lines
if __name__ == "__main__":
    L = lines(); Pm = np.array(list(L.keys()), dtype=np.int64); res = {}
    for n in (32, 64):
        sets, M, cls, _ = mvec(n)
        member = np.zeros((n, len(sets)), dtype=bool)
        for r, T in enumerate(sets):
            for x in T: member[x, r] = True
        hist = collections.Counter()
        for s in range(0, len(Pm), 400):
            F = np.einsum('rqh,lq->lrh', M, Pm[s:s + 400]); z = ~F.any(axis=2)          # (lines, sets)
            cnt = z.astype(np.int32) @ member.T.astype(np.int32)                          # (lines, n): chords through core x
            for v in cnt.ravel(): hist[int(v)] += 1
        res[n] = hist
        small = {k: v for k, v in sorted(hist.items()) if k <= 28}; big = sorted(k for k in hist if k > 28)
        print(f"n={n}: slices (line, x): counts <= 28: {small}")
        print(f"       counts > 28 (coset slices): {big[:12]}{' ...' if len(big) > 12 else ''}")
    m32 = max(k for k in res[32] if k <= 28); 
    print("largest non-growing slice count:", max(k for k in res[64] if k in res[32] and k <= 28))
