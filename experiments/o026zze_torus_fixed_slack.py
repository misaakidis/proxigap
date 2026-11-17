"""Statement S on torus-fixed pencils (scroll note, section 36).  N = 16, k = 8, t = 5; p = 4001 and 65537.

The pencils fixed by every rotation are a = e_i, b = e_j (two monomial syndromes), 28 unordered pairs.
Claims asserted:
  [T] none has correlated agreement at t errors; 24 have no bad finite challenge and 4 have exactly four, all
      singletons, slack 0; identical at both primes.  So sigma + 2r <= 4 <= 2(w - 2)/(c - 1) = 6 on this family.
Runtime: under a second.
"""
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zg_bilinear_count.py")
import itertools, numpy as np
from collections import Counter
src = open(HERE).read().replace("__file__", repr(HERE))
src = src[:src.index('if __name__')]; g = {}; exec(src, g); N, k, t, w, c = g["N"], g["k"], g["t"], g["w"], g["c"]
Ts = list(itertools.combinations(range(N), t)); A6 = None
for p in (4001, 65537):
    gg = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(gg, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; At = g["build"](X, p, t); A6 = g["build"](X, p, t + 1); A4 = g["build"](X, p, t)
    res = Counter(); worst = None
    for i, j in itertools.combinations(range(w), 2):
        a = np.zeros(w, dtype=np.int64); b = np.zeros(w, dtype=np.int64); a[i] = 1; b[j] = 1
        ca = bool((((At @ a) % p == 0).all(1) & ((At @ b) % p == 0).all(1)).any())          # correlated agreement at t errors
        try: M, sigma, r, slack, info = g["analyse"](X, At, Ts, a, b, p)
        except Exception as e: res[("error", type(e).__name__)] += 1; continue
        res[(ca, M, sigma, r, slack)] += 1
        if not ca and (worst is None or slack < worst[0]): worst = (slack, i + 1, j + 1, M, sigma, r, info)
    assert dict(res) == {(False, 0, 0, 0, -20): 24, (False, 4, 4, 0, 0): 4}, res
    print(f"p={p}: (CA at t, M, sigma, r, slack) -> count {dict(sorted(res.items(), key=str))}\n   worst without CA: {worst}", flush=True)
print("PASS")
