"""Statement S fails on sector pencils (scroll note, section 38).  N = 16, k = 8, t = 5; p = 4001 and 65537.

Rotation by an element of order m acts on syndromes by diag(g^j): a fixed pencil has a, b supported on residue classes
of the index mod m.  The twisted reflection x -> 1/x reverses the syndrome vector: a, b palindromic or antipalindromic.
Within a family, bad challenges are forced on random supports (two for mu_2 and the reflection, one for mu_4), pencils
with correlated agreement at t errors are discarded, and the whole configuration is analysed.
Claims asserted (both primes):
  [T] reflection, a and b both palindromic: every analysed pencil but at most a few has negative slack; sigma + 2r
      reaches at least 14 where the Schubert number is 6, with at least 15 bad challenges.
  [T] mu_4, classes (0, 1): pencils with 16 bad challenges, sigma + 2r >= 8, negative slack occur.
  [T] mu_2, classes (0, 1) and reflection (+1, -1): slack >= 0 and sigma + 2r <= 6 throughout.
Runtime: about 40 seconds.
"""
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zg_bilinear_count.py")
import itertools, sys, numpy as np
from collections import Counter
src = open(HERE).read().replace("__file__", repr(HERE)); src = src[:src.index('if __name__')]; g = {}; exec(src, g)
N, k, t, w, c = g["N"], g["k"], g["t"], g["w"], g["c"]; Ts = list(itertools.combinations(range(N), t))
def fam_rot(m, r, r2):
    ia = [j for j in range(w) if (j + 1) % m == r]; ib = [j for j in range(w) if (j + 1) % m == r2]
    B = np.zeros((2 * w, len(ia) + len(ib)), dtype=np.int64)
    for n, j in enumerate(ia): B[j, n] = 1
    for n, j in enumerate(ib): B[w + j, len(ia) + n] = 1
    return B
def fam_ref(sa, sb):
    B = np.zeros((2 * w, w), dtype=np.int64)
    for n in range(w // 2):
        B[n, n] = 1; B[w - 1 - n, n] = sa; B[w + n, w // 2 + n] = 1; B[2 * w - 1 - n, w // 2 + n] = sb
    return B
def run(p, fams, trials, out):
    gg = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(gg, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; At = g["build"](X, p, t); rng = np.random.default_rng(7)
    for name, B, forced in fams:
        hist = Counter(); kept = 0
        for _ in range(trials):
            idx = rng.choice(len(At), forced, replace=False); zf = rng.choice(np.arange(1, p), forced, replace=False)
            Mx = np.concatenate([np.concatenate([At[n], (int(z) * At[n]) % p], axis=1) for n, z in zip(idx, zf)])
            y, rk = g["nullvec"]((Mx @ B) % p, p); v = (B @ np.array(y, dtype=np.int64)) % p; a, b = v[:w], v[w:]
            if not a.any() or not b.any() or g["proportional"](a, b, p): continue
            if (((At @ a) % p == 0).all(1) & ((At @ b) % p == 0).all(1)).any(): continue          # correlated agreement
            M, sigma, r, slack, info = g["analyse"](X, At, Ts, a, b, p)
            if sigma + 2 * r < 3: continue
            kept += 1; hist[(M, sigma, r, slack)] += 1
        mn = min((s for (_, _, _, s) in hist), default=None); out[(p, name)] = (kept, mn, max((M for (M, _, _, _) in hist), default=0), max((s_ + 2 * r_ for (_, s_, r_, _) in hist), default=0))
        print(f"p={p} {name:<14}: {kept} pencils, min slack {mn}, max M {out[(p, name)][2]}, max sigma+2r {out[(p, name)][3]};  {dict(sorted(hist.items()))}", flush=True)
if __name__ == "__main__":
    fams = [("mu_2 (0,1)", fam_rot(2, 0, 1), 2), ("mu_4 (0,1)", fam_rot(4, 0, 1), 1), ("refl (+1,+1)", fam_ref(1, 1), 2), ("refl (+1,-1)", fam_ref(1, -1), 2)]
    out = {}
    for p in (4001, 65537):
        run(p, fams, 120, out)
        assert out[(p, "refl (+1,+1)")][1] < 0 and out[(p, "refl (+1,+1)")][3] >= 14 and out[(p, "refl (+1,+1)")][2] >= 15
        assert out[(p, "mu_4 (0,1)")][1] < 0 and out[(p, "mu_4 (0,1)")][3] >= 8 and out[(p, "mu_4 (0,1)")][2] == 16
        assert out[(p, "mu_2 (0,1)")][1] >= 0 and out[(p, "mu_2 (0,1)")][3] <= 6 and out[(p, "refl (+1,-1)")][1] >= 0 and out[(p, "refl (+1,-1)")][3] <= 6
    print("PASS")
